set_option warningAsError true
namespace Aschenbrenner.Causal
structure MoatBounds where
  supply : Nat
  erosion : Nat
  contract : Nat

def MoatBounds.months (b : MoatBounds) : Nat :=
  min (min b.supply b.erosion) b.contract

theorem boundedBySupply (b : MoatBounds) : b.months ≤ b.supply :=
  Nat.le_trans (Nat.min_le_left _ _) (Nat.min_le_left _ _)

theorem boundedByErosion (b : MoatBounds) : b.months ≤ b.erosion :=
  Nat.le_trans (Nat.min_le_left _ _) (Nat.min_le_right _ _)

theorem boundedByContract (b : MoatBounds) : b.months ≤ b.contract :=
  Nat.min_le_right _ _

structure Context where
  scenario : String
  asOf : Nat
  discountBps : Nat
  currency : String

structure Valuation (ctx : Context) where
  equityValue : Int
  modeledEquityValue : Int

def gap {ctx : Context} (v : Valuation ctx) : Int :=
  v.modeledEquityValue - v.equityValue

def dominates {ctx : Context} (a b : Valuation ctx) : Prop :=
  0 < a.equityValue ∧ 0 < b.equityValue ∧ 0 < gap a ∧
    gap b * a.equityValue < gap a * b.equityValue

theorem noDominanceWithoutPositiveGap {ctx : Context} (a b : Valuation ctx)
    (h : gap a ≤ 0) : ¬ dominates a b := by
  intro hd
  have hPositive := hd.2.2.1
  omega

#print axioms boundedBySupply
#print axioms boundedByErosion
#print axioms boundedByContract
#print axioms noDominanceWithoutPositiveGap
end Aschenbrenner.Causal
