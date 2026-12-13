import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Algebra.Group.Prod

namespace Sun

/-- The wrapped successor, copied from the credited modular construction. -/
def next {r : ℕ} (i : Fin r) : Fin r :=
  ⟨if i.val+1 < r then i.val+1 else 0, by split <;> omega⟩

end Sun
/-!
Both transport statements of the finite-ring paper. A table here is given
by equivalences and its exact edge equations. The finite witnesses in
DaisyTables are checked separately using List.Perm, without an adapter.
Project direction: Willy Nilsson. Technical work: ChatGPT/Codex.
pack_next_inner and pack_next_wrap reproduce the corresponding private
lemmas of Sun from daisy-chains-lean, commit 1ea904cd8fa8d47947449047a052dff5b405bae0.
-/
namespace DaisyLift
open Sun
noncomputable section

private theorem pack_next_inner {s r : ℕ} (j : Fin s) (i : Fin r) (hi : i.val+1 < r) :
    next (finProdFinEquiv (j,i)) = finProdFinEquiv (j,next i) := by
  apply Fin.ext
  have h := j.isLt
  have h' : r * (j.val+1) ≤ r * s := Nat.mul_le_mul_left r (by omega)
  rw [Nat.mul_add, Nat.mul_one] at h'
  change (if i.val+r*j.val+1 < s*r then i.val+r*j.val+1 else 0) = (if i.val+1 < r then i.val+1 else 0)+r*j.val
  rw [Nat.mul_comm s r, if_pos (by omega), if_pos hi]
  omega

private theorem pack_next_wrap {s r : ℕ} (j : Fin s) (i : Fin r) (hi : ¬ i.val+1 < r) :
    next (finProdFinEquiv (j,i)) = finProdFinEquiv (next j,next i) := by
  apply Fin.ext
  have h := i.isLt
  have hj := j.isLt
  have hi' : i.val+1=r := by omega
  change (if i.val+r*j.val+1 < s*r then i.val+r*j.val+1 else 0) =
    (if i.val+1 < r then i.val+1 else 0)+r*(if j.val+1 < s then j.val+1 else 0)
  rw [if_neg hi, Nat.zero_add, Nat.mul_comm s r]
  have form : i.val+r*j.val+1 = r*(j.val+1) := by rw [Nat.mul_add,Nat.mul_one]; omega
  rw [form]
  by_cases H : j.val+1 < s
  · rw [if_pos H, if_pos (Nat.mul_lt_mul_of_pos_left H (by omega))]
  · have K : j.val+1=s := by omega
    rw [if_neg H, K, if_neg (by omega), Nat.mul_zero]


variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

structure Chain (S : Set A) where
  len : ℕ
  pos : 0 < len
  v : Fin len ≃ S
  d : Fin len ≃ S
  edge : ∀ i, (d i : A) = (v i : A) - (v (next i) : A)

structure Rows (S : Set A) (r : ℕ) where
  wid : ℕ
  pos : 0 < wid
  v : Fin r → (Fin wid ≃ S)
  d : Fin r → (Fin wid ≃ S)
  inner : ∀ i j, i.val+1 < r →
    (d i j : A) = (v i j : A) - (v (next i) j : A)
  wrap : ∀ i j, ¬i.val+1 < r →
    (d i j : A) = (v i j : A) - (v (next i) (next j) : A)

def pairs {S : Set A} {T : Set B} : (S × T) ≃ {p : A × B // p.1 ∈ S ∧ p.2 ∈ T} where
  toFun p := ⟨(p.1,p.2),p.1.property,p.2.property⟩
  invFun p := (⟨p.val.1,p.property.1⟩,⟨p.val.2,p.property.2⟩)
  left_inv _ := rfl
  right_inv _ := rfl

def pack {U V : Type*} {r s : ℕ}
    (a : Fin r ≃ U) (t : Fin r → Fin s ≃ V) : Fin (s*r) ≃ U × V :=
  finProdFinEquiv.symm.trans ((Equiv.prodComm _ _).trans (a.prodShear t))

theorem pack_at {U V : Type*} {r s : ℕ}
    (a : Fin r ≃ U) (t : Fin r → Fin s ≃ V) (i : Fin r) (j : Fin s) :
    pack a t (finProdFinEquiv (j,i)) = (a i,t i j) := by
  simp [pack,Equiv.prodShear]

def product {S : Set A} {T : Set B} (c : Chain S) (t : Rows T c.len) :
    Chain {p : A × B | p.1 ∈ S ∧ p.2 ∈ T} where
  len := t.wid * c.len
  pos := Nat.mul_pos t.pos c.pos
  v := (pack c.v t.v).trans pairs
  d := (pack c.d t.d).trans pairs
  edge k := by
    obtain ⟨⟨j,i⟩,rfl⟩ := finProdFinEquiv.surjective k
    by_cases h : i.val+1 < c.len
    · simp only [pack_next_inner j i h, Equiv.trans_apply, pack_at]
      exact Prod.ext (c.edge i) (t.inner i j h)
    · simp only [pack_next_wrap j i h, Equiv.trans_apply, pack_at]
      exact Prod.ext (c.edge i) (t.wrap i j h)

def kernelSet (π : A →+ B) : Set A := {x | π x = 0}

def fiberEquiv (π : A →+ B) {S : Set B} {r s : ℕ}
    (a : Fin r ≃ S) (t : Fin r → Fin s ≃ kernelSet π)
    (u : Fin r → A) (hu : ∀ i, π (u i) = (a i : B)) :
    Fin (s*r) ≃ {x : A // π x ∈ S} := by
  let f : Fin r × Fin s → {x : A // π x ∈ S} :=
    fun p => ⟨u p.1 + (t p.1 p.2 : A), by
      have hh : π (t p.1 p.2 : A) = 0 := (t p.1 p.2).property
      rw [map_add,hu,hh,add_zero]
      exact (a p.1).property⟩
  have proj (p : Fin r × Fin s) : π (f p).val = (a p.1 : B) := by
    have hh : π (t p.1 p.2 : A) = 0 := (t p.1 p.2).property
    change π (u p.1 + _) = _
    rw [map_add,hu,hh,add_zero]
  have hf : Function.Bijective f := by
    constructor
    · rintro ⟨i,j⟩ ⟨i',j'⟩ h
      have e : (a i : B) = (a i' : B) :=
        (proj (i,j)).symm.trans ((congrArg (fun x => π x.val) h).trans (proj (i',j')))
      obtain rfl := a.injective (Subtype.ext e)
      have hh : u i + (t i j : A) = u i + (t i j' : A) := congrArg Subtype.val h
      obtain rfl := (t i).injective (Subtype.ext (add_left_cancel hh))
      rfl
    · intro x
      obtain ⟨i,hi⟩ := a.surjective ⟨π x.val,x.property⟩
      have hi' : (a i : B) = π x.val := congrArg Subtype.val hi
      have hk : x.val - u i ∈ kernelSet π := by
        change π (x.val - u i) = 0
        rw [map_sub,hu,hi',sub_self]
      obtain ⟨j,hj⟩ := (t i).surjective ⟨x.val-u i,hk⟩
      have hj' : (t i j : A) = x.val-u i := congrArg Subtype.val hj
      refine ⟨(i,j),Subtype.ext ?_⟩
      change u i + (t i j : A) = x.val
      rw [hj',add_comm,sub_add_cancel]
  exact finProdFinEquiv.symm.trans ((Equiv.prodComm _ _).trans (Equiv.ofBijective f hf))

theorem fiber_at (π : A →+ B) {S : Set B} {r s : ℕ}
    (a : Fin r ≃ S) (t : Fin r → Fin s ≃ kernelSet π)
    (u : Fin r → A) (hu : ∀ i, π (u i) = (a i : B)) (i : Fin r) (j : Fin s) :
    (fiberEquiv π a t u hu (finProdFinEquiv (j,i)) : A) = u i + (t i j : A) := by
  simp [fiberEquiv, Equiv.ofBijective]

def pull (π : A →+ B) (onto : Function.Surjective π) {S : Set B}
    (c : Chain S) (t : Rows (kernelSet π) c.len) : Chain {x : A | π x ∈ S} := by
  let u := fun i => Classical.choose (onto (c.v i : B))
  have hu (i) : π (u i) = (c.v i : B) := Classical.choose_spec (onto (c.v i : B))
  let v := fun i => u i - u (next i)
  have hv (i) : π (v i) = (c.d i : B) := by
    unfold v
    rw [map_sub,hu,hu,c.edge]
  refine ⟨t.wid * c.len, Nat.mul_pos t.pos c.pos,
      fiberEquiv π c.v t.v u hu, fiberEquiv π c.d t.d v hv, ?_⟩
  intro k
  obtain ⟨⟨j,i⟩,rfl⟩ := finProdFinEquiv.surjective k
  by_cases h : i.val+1 < c.len
  · rw [pack_next_inner j i h,fiber_at π c.d t.d v hv,fiber_at π c.v t.v u hu,fiber_at π c.v t.v u hu,t.inner i j h]
    unfold v
    rw [sub_add_sub_comm]
  · rw [pack_next_wrap j i h,fiber_at π c.d t.d v hv,fiber_at π c.v t.v u hu,fiber_at π c.v t.v u hu,t.wrap i j h]
    unfold v
    rw [sub_add_sub_comm]

#print axioms product
#print axioms pull
end
end DaisyLift

