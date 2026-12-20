mod policy;

use std::collections::HashMap;
use std::env;
use std::ffi::OsStr;
use std::io::{BufRead, BufReader};
use std::process::{Command, ExitCode, Stdio};

const FIELDS: [&str; 5] = [
    "settle_rows.justification",
    "content_candidates.witness",
    "content_candidates.lean_statement",
    "content_candidates.dominator_check",
    "cover_rows.clause_text",
];

#[derive(Default)]
struct Frequencies {
    rows: u64,
    counts: HashMap<String, (u64, u64)>,
    top_count: u64,
    top_position: u64,
    top_text: String,
}

impl Frequencies {
    fn record(&mut self, key: String, text: String) {
        let (count, position) = self.counts.entry(key).or_insert((0, self.rows));
        self.rows += 1;
        *count += 1;
        if *count > self.top_count || (*count == self.top_count && *position < self.top_position) {
            self.top_count = *count;
            self.top_position = *position;
            self.top_text = text;
        }
    }

    fn flagged(&self) -> bool {
        policy::templated(self.rows, self.counts.len() as u64, self.top_count)
    }
}

fn inspect(file: &OsStr) -> Result<bool, String> {
    let mut child = Command::new("python3")
        .args(["-I", "-S", "-c", include_str!("read_fields.py")])
        .arg(file)
        .stdout(Stdio::piped())
        .spawn()
        .map_err(|error| error.to_string())?;
    let mut counters: HashMap<String, Frequencies> = HashMap::new();
    for record in BufReader::new(child.stdout.take().unwrap()).lines() {
        let line = record.map_err(|error| error.to_string())?;
        let [field, key, display]: [String; 3] =
            serde_json::from_str(&line).map_err(|error| error.to_string())?;
        counters.entry(field).or_default().record(key, display);
    }
    let status = child.wait().map_err(|error| error.to_string())?;
    if !status.success() {
        return Err("unable to read the scan result".into());
    }
    let mut hits = 0;
    for field in FIELDS {
        let Some(values) = counters.get(field).filter(|values| values.rows >= 3) else {
            continue;
        };
        let repeated = values.flagged();
        let marker = if repeated { "   TEMPLATE" } else { "" };
        println!(
            "{field}: rows={} distinct={} most_common_count={}{marker}",
            values.rows,
            values.counts.len(),
            values.top_count
        );
        if repeated {
            println!("   repeated text: {}", values.top_text);
            hits += 1;
        }
    }
    println!("SCAN_TEMPLATE_CHECK templated_fields={hits}");
    Ok(hits == 0)
}

fn selftest() -> bool {
    let cases = [
        ("positive: one sentence repeated 10x", 10, 1, 10, 1, 1),
        (
            "positive: 103 identical candidates (the 2026-09-16 case)",
            103,
            1,
            103,
            3,
            3,
        ),
        ("negative: every row distinct", 20, 20, 1, 1, 0),
        (
            "negative: a few legitimate repeats of one shared reason",
            19,
            17,
            3,
            1,
            0,
        ),
        ("negative: below the three-row floor", 2, 1, 2, 1, 0),
        (
            "negative: three of eight repeated is below the threshold",
            8,
            6,
            3,
            1,
            0,
        ),
        (
            "positive: four of eight repeated is at the threshold",
            8,
            5,
            4,
            1,
            1,
        ),
    ];
    let mut failures = 0;
    for (name, rows, distinct, top, fields, expected) in cases {
        let got = if policy::templated(rows, distinct, top) {
            fields
        } else {
            0
        };
        let label = if got == expected {
            "ok  "
        } else {
            failures += 1;
            "FAIL"
        };
        println!("  {label} {name:56} expected={expected} got={got}");
    }
    let label = if failures == 0 { "PASS" } else { "FAIL" };
    println!("SELFTEST_{label} cases={} failed={failures}", cases.len());
    failures == 0
}

fn main() -> ExitCode {
    let arguments: Vec<_> = env::args_os().skip(1).collect();
    let result = if arguments.iter().any(|option| option == "--selftest") {
        Ok(selftest())
    } else if let Some(file) = arguments.first() {
        inspect(file)
    } else {
        Err("a scan result JSON path is required".into())
    };
    match result {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::FAILURE,
        Err(error) => {
            eprintln!("{error}");
            ExitCode::FAILURE
        }
    }
}
