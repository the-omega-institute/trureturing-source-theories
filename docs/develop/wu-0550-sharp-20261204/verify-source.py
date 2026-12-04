"""Portable packaging check of the exact preappend sources and declared override.

The preserved author and independent audit programs remain unmodified.
This checker uses pinned-inputs, never the live appended theory checkout.
"""
import ast
import hashlib
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def functions(source):
    return {n.name: ast.dump(n, include_attributes=False)
            for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)}


def literal(source, name):
    return next(ast.literal_eval(n.value) for n in ast.parse(source).body
                if isinstance(n, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == name for t in n.targets))


def main():
    require(sys.implementation.name == "cpython" and sys.version_info[:2] == (3, 12),
            "Use CPython 3.12 for the preserved AST seals")
    require(not sys.flags.optimize, "Assertions must be enabled")
    root = Path(__file__).resolve().parent
    record = json.loads((root / "recovery.json").read_text())
    require(record["theory_pin"] == "d57fc4b30997e6c7bf2462ad564a251114cc4817", "Wrong proof pin")
    readback = json.loads((root / "source-readback.json").read_text())
    require(readback["status"] == "PASS", "Missing exact Git-object readback")
    for name, expected in record["theory_objects_read"].items():
        require(identity(root / "pinned-inputs" / (Path(name).stem + ".txt")) == expected,
                "Pinned snapshot differs: " + name)
        require(readback["pins"][record["theory_pin"]][name] == expected,
                "Proof-pin readback differs: " + name)
    volume = (root / "pinned-inputs/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.txt").read_text()

    def published(section):
        return volume.split("### " + section + ".", 1)[1].split("```python\n", 1)[1].split("```", 1)[0]

    source = (root / "sharp_replay.py").read_text()
    own, old, supplement = map(functions, [source, published("72.8"), published("72.12")])
    names = ["sqrt_up", "hellinger_tile", "log_series", "logs", "cube_up",
             "entropy_lower", "entropy_upper", "alpha_lower_times", "alpha_upper_times",
             "cold_cell", "dual_correction_lower", "kl_tile", "recovery_correction_lower",
             "algebra_audit", "variable_warm_gain", "coupled_thermal_residual",
             "cap_derivative", "cold_formula", "entropy_warm_lower", "energy_cover", "sector"]
    for name in names:
        require(own[name] == old[name], "Published function differs: " + name)
    for name in ["joint_thermal_bounds", "joint_warm_gain", "joint_coupling_audit"]:
        require(own[name] == supplement[name], "Published completion differs: " + name)
    cold = literal(source, "COLD_SOURCE")
    require(cold == literal(published("72.8"), "COLD_SOURCE"), "Embedded signed cold source differs")
    node = next(n for n in ast.parse(published("72.8")).body
                if isinstance(n, ast.FunctionDef) and n.name == "cold_formula")
    expected = ast.get_source_segment(published("72.8"), node)
    changes = [
        ("def cold_formula(", "def sharp_cold_formula("),
        ("ebar,tmin,_=coupled_thermal_residual(s,v,kb)", "_,ebar,tmin,_=joint_thermal_bounds(s,v,kb)"),
        ("beta=tmin/3-ebar.sqrt()", "beta=(tmin-I(8).sqrt()*ebar.sqrt())/3"),
        ("eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)",
         "gap=beta-eta.sqrt()\n    dg=(gap**2+4*u).sqrt()\n    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)"),
        ("tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()", "tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()"),
        ("Residual-refined physical signed deficit floor, plus q derivative.",
         "Sharper orthogonal thermal floor and graph angle; see sharpening.txt.")]
    for before, after in changes:
        require(expected.count(before) == 1, "Ambiguous declared substitution")
        expected = expected.replace(before, after, 1)
    require(own["sharp_cold_formula"] == functions(expected)["sharp_cold_formula"],
            "Runtime signed formula or its derivative differs from the declared substitutions")
    require(source.count("cold_formula=sharp_cold_formula") == 1, "Wrong runtime override")
    baseline = functions((root / "replay.py").read_text())
    require(all(own[n] == baseline[n] for n in baseline if n != "provenance_audit"),
            "An inherited baseline mathematical function changed")
    author = json.loads((root / "sharp-validation.json").read_text())
    independent = json.loads((root / "independent/validator.stdout.json").read_text())
    observations = {"elapsed_seconds_display_only", "maximum_resident_set_size_platform_units"}
    require({k: v for k, v in author.items() if k not in observations} ==
            {k: v for k, v in independent.items() if k not in observations},
            "Retained independent validator fields differ")
    require(independent["status"] == "PASS", "Missing independent validation PASS")
    print(json.dumps({"status": "PASS", "role": "portable publication source check; no new independent review",
                      "theory_pin": record["theory_pin"], "pinned_volumes": 4,
                      "original_function_ast_matches": len(names), "completion_ast_matches": 3,
                      "declared_runtime_substitution_only": True,
                      "embedded_cold_source_sha256": hashlib.sha256(cold.encode()).hexdigest(),
                      "retained_deterministic_validation_fields_match": len(independent) - len(observations),
                      "live_checkout_read": False}, indent=2))


if __name__ == "__main__":
    main()
