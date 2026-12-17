set_option warningAsError true
inductive EvidenceKind where
  | primary | externalClaim | estimate | proxy | unobservable | synthetic
  deriving DecidableEq

structure Gap where
  checkedAndMissing : String
  nextSource : String
  changeCondition : String
  nonempty : checkedAndMissing ≠ "" ∧ nextSource ≠ "" ∧ changeCondition ≠ ""

inductive Judgment where
  | supported | refuted | indeterminate (gap : Gap)

def decideComparison (independentSupport : Bool) (gap : Gap) : Judgment :=
  if independentSupport then .supported else .indeterminate gap

theorem noAutomaticReversal (gap : Gap) :
    decideComparison false gap = .indeterminate gap := rfl

#print axioms noAutomaticReversal
