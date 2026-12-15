import Mathlib

/-!
# Generic, proved-sound checker for balanced colourings (Erdős #617 family)

`existsIndep c k m cand` searches the list `cand` for `m` vertices with no edge of colour `k`
(colour of pair (i, j) given by `c i j`). `existsIndep_complete` proves the search is complete:
if such a set exists, the search returns `true`. So a run returning `false` for every colour
proves that every (r+1)-set sees every colour. Only this file needs human review; certificate
files just plug in a colour table and run the check.
-/

namespace P617

/-- `anyTail f l` is true if `f v rest` holds for some split `l = _ ++ v :: rest`. -/
def anyTail (f : ℕ → List ℕ → Bool) : List ℕ → Bool
  | [] => false
  | v :: rest => f v rest || anyTail f rest

/-- Exhaustive search for an independent set of size `m` in the colour-`k` graph
(structural recursion, so the kernel can evaluate it). -/
def existsIndep (c : ℕ → ℕ → ℕ) (k : ℕ) : ℕ → List ℕ → Bool
  | 0, _ => true
  | m + 1, l => anyTail (fun v rest => existsIndep c k m (rest.filter (fun w => c v w != k))) l

@[simp] theorem existsIndep_zero (c : ℕ → ℕ → ℕ) (k : ℕ) (l : List ℕ) :
    existsIndep c k 0 l = true := by rfl

@[simp] theorem existsIndep_succ_nil (c : ℕ → ℕ → ℕ) (k m : ℕ) :
    existsIndep c k (m + 1) [] = false := by rfl

theorem existsIndep_succ_cons (c : ℕ → ℕ → ℕ) (k m v : ℕ) (rest : List ℕ) :
    existsIndep c k (m + 1) (v :: rest) =
      (existsIndep c k m (rest.filter (fun w => c v w != k)) || existsIndep c k (m + 1) rest) := by rfl

theorem existsIndep_complete (c : ℕ → ℕ → ℕ) (k : ℕ) :
    ∀ (cand : List ℕ) (m : ℕ) (S : Finset ℕ), (∀ x ∈ S, x ∈ cand) → S.card = m →
      (∀ u ∈ S, ∀ v ∈ S, u ≠ v → c u v ≠ k) → existsIndep c k m cand = true
  | [], m, S, hsub, hcard, _ => by
    have hS : S = ∅ := by
      ext x; simp only [Finset.notMem_empty, iff_false]; intro hx; simpa using hsub x hx
    subst hS
    subst hcard
    simp
  | v :: rest, 0, S, _, _, _ => existsIndep_zero c k _
  | v :: rest, m + 1, S, hsub, hcard, hind => by
    simp only [existsIndep_succ_cons, Bool.or_eq_true]
    by_cases hv : v ∈ S
    · left
      refine existsIndep_complete c k (rest.filter (fun w => c v w != k)) m (S.erase v) ?_ ?_ ?_
      · intro x hx
        have hxv : x ≠ v := Finset.ne_of_mem_erase hx
        have hxS : x ∈ S := Finset.mem_of_mem_erase hx
        rw [List.mem_filter]
        refine ⟨?_, ?_⟩
        · rcases List.mem_cons.mp (hsub x hxS) with h | h
          · exact absurd h hxv
          · exact h
        · simpa using hind v hv x hxS (Ne.symm hxv)
      · rw [Finset.card_erase_of_mem hv, hcard]; rfl
      · intro u hu w hw huw
        exact hind u (Finset.mem_of_mem_erase hu) w (Finset.mem_of_mem_erase hw) huw
    · right
      refine existsIndep_complete c k rest (m + 1) S ?_ hcard hind
      intro x hx
      rcases List.mem_cons.mp (hsub x hx) with h | h
      · exact absurd (h ▸ hx) hv
      · exact h
termination_by cand => cand.length
decreasing_by
  all_goals simp only [List.length_cons]
  all_goals first
    | exact Nat.lt_succ_of_le (List.length_filter_le _ _)
    | exact Nat.lt_succ_self _

/-- Bridge to the formal-conjectures shape: if the search fails for every colour, every
(r+1)-subset of `Fin n` sees every colour. -/
theorem balanced_of_check {n r : ℕ} (c : ℕ → ℕ → ℕ) (coloring : Sym2 (Fin n) → Fin r)
    (hcol : ∀ u v : Fin n, (coloring s(u, v)).val = c u.val v.val)
    (hchk : ∀ k < r, existsIndep c k (r + 1) (List.range n) = false) :
    ∀ (S : Finset (Fin n)) (k : Fin r), S.card = r + 1 →
      ∃ u ∈ S, ∃ v ∈ S, u ≠ v ∧ coloring s(u, v) = k := by
  intro S k hS
  by_contra hcon
  push Not at hcon
  have htrue : existsIndep c k.val (r + 1) (List.range n) = true := by
    apply existsIndep_complete c k.val (List.range n) (r + 1) (S.map Fin.valEmbedding)
    · intro x hx
      obtain ⟨y, _, rfl⟩ := Finset.mem_map.mp hx
      simp
    · simpa using hS
    · intro u hu v hv huv
      obtain ⟨u', hu', rfl⟩ := Finset.mem_map.mp hu
      obtain ⟨v', hv', rfl⟩ := Finset.mem_map.mp hv
      have hne : u' ≠ v' := fun h => huv (by rw [h])
      intro hc
      apply hcon u' hu' v' hv' hne
      apply Fin.ext
      rw [hcol]
      exact hc
  rw [hchk k.val k.isLt] at htrue
  exact Bool.false_ne_true htrue

end P617
