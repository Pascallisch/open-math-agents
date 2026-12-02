import Std

/-! Interval extension for subset sums of a list. Each occurrence may be chosen once. -/
namespace SubsetSumIntervals

def Covers (pool : List Nat) (low high : Nat) : Prop :=
  ∀ target, low ≤ target → target ≤ high →
    ∃ chosen : List Nat, chosen.Sublist pool ∧ chosen.sum = target

theorem extend_one {pool : List Nat} {low high coin : Nat}
    (hcover : Covers pool low high) (hne : low ≤ high)
    (hcoin : coin ≤ high - low + 1) :
    Covers (pool ++ [coin]) low (high + coin) := by
  intro target hlo hhi
  by_cases hold : target ≤ high
  · obtain ⟨chosen, hsub, hsum⟩ := hcover target hlo hold
    exact ⟨chosen, hsub.trans (List.sublist_append_left ..), hsum⟩
  · obtain ⟨chosen, hsub, hsum⟩ := hcover (target - coin) (by omega) (by omega)
    refine ⟨chosen ++ [coin], hsub.append_right _, ?_⟩
    simp only [List.sum_append, List.sum_cons, List.sum_nil, Nat.add_zero, hsum]
    omega

/-- Each new coin, after scaling, must fit the interval width accumulated so far. -/
def PrefixBound (p width : Nat) (coins : List Nat) : Prop :=
  ∀ (before : List Nat) (coin : Nat) (after : List Nat),
    coins = before ++ coin :: after → p * coin ≤ width + p * before.sum

theorem extend_scaled {p : Nat} (coins : List Nat)
    {pool : List Nat} {low high : Nat} (hcover : Covers pool low high)
    (hne : low ≤ high) (hbound : PrefixBound p (high - low + 1) coins) :
    Covers (pool ++ coins.map (p * ·)) low (high + p * coins.sum) := by
  induction coins generalizing pool high with
  | nil => simpa using hcover
  | cons c cs ih =>
    have hc : p * c ≤ high - low + 1 := by
      simpa using hbound [] c cs rfl
    have hmore : PrefixBound p (high + p * c - low + 1) cs := by
      intro before coin after h
      have hh := hbound (c :: before) coin after (by simp [h])
      simp only [List.sum_cons, Nat.mul_add] at hh
      omega
    have result := ih (extend_one hcover hne hc) (by omega) hmore
    simpa [List.sum_cons, Nat.mul_add, List.append_assoc, Nat.add_assoc] using result

/-- A covered central interval for a list of total weight T extends to the same
margin from each end after adjoining its scaled copy. -/
theorem scaled_copy_covers {coins : List Nat} {p L T : Nat}
    (htotal : coins.sum = T) (hmargin : 2 * L ≤ T)
    (hcover : Covers coins L (T - L))
    (hbound : PrefixBound p (T - 2 * L + 1) coins) :
    Covers (coins ++ coins.map (p * ·)) L ((1 + p) * T - L) := by
  have hwidth : T - L - L + 1 = T - 2 * L + 1 := by omega
  have hb : PrefixBound p (T - L - L + 1) coins := by simpa [hwidth] using hbound
  have result := extend_scaled coins hcover (by omega) hb
  rw [htotal] at result
  have hend : T - L + p * T = (1 + p) * T - L := by
    rw [Nat.add_mul, Nat.one_mul]
    omega
  simpa [hend] using result

theorem prefix_cons_iff {p width c : Nat} {cs : List Nat} :
    PrefixBound p width (c :: cs) ↔
      p * c ≤ width ∧ PrefixBound p (width + p * c) cs := by
  constructor
  · intro h
    constructor
    · simpa using h [] c cs rfl
    · intro before coin after heq
      have step := h (c :: before) coin after (by simp [heq])
      simpa [List.sum_cons, Nat.mul_add, Nat.add_assoc] using step
  · rintro ⟨hc, hcs⟩ before coin after heq
    cases before with
    | nil =>
      obtain ⟨rfl, rfl⟩ := List.cons.inj heq
      simpa using hc
    | cons a as =>
      obtain ⟨rfl, htail⟩ := List.cons.inj heq
      simpa [List.sum_cons, Nat.mul_add, Nat.add_assoc] using hcs as coin after htail

theorem prefix_append {p width : Nat} (xs ys : List Nat)
    (hx : PrefixBound p width xs) (hy : PrefixBound p (width + p * xs.sum) ys) :
    PrefixBound p width (xs ++ ys) := by
  induction xs generalizing width with
  | nil => simpa using hy
  | cons c cs ih =>
    obtain ⟨hc, hcs⟩ := prefix_cons_iff.mp hx
    apply prefix_cons_iff.mpr
    refine ⟨hc, ih hcs ?_⟩
    simpa [List.sum_cons, Nat.mul_add, Nat.add_assoc] using hy

theorem prefix_map {p width : Nat} (xs : List Nat) (h : PrefixBound p width xs) :
    PrefixBound 1 width (xs.map (p * ·)) := by
  induction xs generalizing width with
  | nil =>
    intro before c after heq
    have := congrArg List.length heq
    simp at this
  | cons c cs ih =>
    obtain ⟨hc, hcs⟩ := prefix_cons_iff.mp h
    apply prefix_cons_iff.mpr
    simpa using And.intro hc (ih hcs)

theorem sum_scaled (p : Nat) (coins : List Nat) :
    (coins.map (p * ·)).sum = p * coins.sum := by
  induction coins with
  | nil => simp
  | cons c cs ih => simp [List.sum_cons, Nat.mul_add, ih]

/-- Full step for iterating the interval certificate. The enlarged list has the
stated total, the same central margin, and the same prefix ordering bound g. -/
theorem scaled_copy_invariant {coins : List Nat} {p L T g : Nat}
    (htotal : coins.sum = T) (hmargin : 2 * L ≤ T)
    (hcover : Covers coins L (T - L))
    (horder : PrefixBound 1 g coins) (hg : 1 ≤ g)
    (hfit : p * g ≤ T - 2 * L + 1) :
    let enlarged := coins ++ coins.map (p * ·)
    let newTotal := (1 + p) * T
    enlarged.sum = newTotal ∧ 2 * L ≤ newTotal ∧
      Covers enlarged L (newTotal - L) ∧ PrefixBound 1 g enlarged := by
  have bound (width : Nat) (hw : p * g ≤ width) : PrefixBound p width coins := by
    intro before c after heq
    have hold : c ≤ g + before.sum := by simpa using horder before c after heq
    have hmul := Nat.mul_le_mul_left p hold
    rw [Nat.mul_add] at hmul
    omega
  refine ⟨?_, ?_, scaled_copy_covers htotal hmargin hcover (bound _ hfit), ?_⟩
  · simp [List.sum_append, sum_scaled, htotal, Nat.add_mul]
  · rw [Nat.add_mul, Nat.one_mul]
    omega
  · apply prefix_append _ _ horder
    apply prefix_map
    apply bound
    simp only [Nat.one_mul, htotal]
    omega

end SubsetSumIntervals
