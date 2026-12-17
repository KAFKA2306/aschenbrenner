import Std

set_option warningAsError true

-- Inputs are Gregorian dates converted to ordinals at the file boundary.
-- Date-only evidence on the decision day is excluded conservatively.
def admissible (published cutoff : Nat) : Bool := decide (published < cutoff)

theorem sameDayOrLaterRejected (published cutoff : Nat) (h : cutoff ≤ published) :
    admissible published cutoff = false := by
  simp [admissible, Nat.not_lt.mpr h]

def main (args : List String) : IO UInt32 := do
  match args with
  | cutoff :: dates =>
    match cutoff.toNat?, dates.mapM String.toNat? with
    | some limit, some (head :: tail) =>
      match (head :: tail).find? (fun published => !admissible published limit) with
      | none => return 0
      | some rejected =>
        IO.eprintln rejected
        return 1
    | _, _ => return 2
  | [] => return 2
