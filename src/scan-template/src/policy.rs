#![allow(unexpected_cfgs)]
#[cfg(not(verus_keep_ghost))]
use verus_builtin_macros::verus;
#[cfg(verus_keep_ghost)]
use vstd::prelude::*;

verus! {
pub fn templated(rows: u64, distinct: u64, top: u64) -> (flag: bool)
    ensures
        flag == (rows >= 3 && (distinct <= (if rows / 4 >= 1 { rows / 4 } else { 1 })
                              || top >= (if rows / 2 >= 3 { rows / 2 } else { 3 }))),
{
    if rows < 3 {
        return false;
    }
    (distinct <= 1 || distinct <= rows / 4) || (top >= 3 && top >= rows / 2)
}
}
