# Two checks for a qubit–qutrit link
December 4, 2026 · Source revision a28db8998bce5bd5ef11195c05f13c86cd9dac5c

## 1. The Fourier example in Compendium §3.1

The passage following Eq. (2) describes a trine, so the squared inner product between any two distinct normalized far states should equal 1/4. In the printed order the displayed coordinates instead give 0.976627109, 0.066987298 and 0.011686445. These overlaps are invariant under ray phases and a common unitary change of qubit basis. [Pinned Compendium text, lines 208–216](https://github.com/physical-superintelligence/chain-theory/blob/a28db8998bce5bd5ef11195c05f13c86cd9dac5c/compendium/tex/parts/01-framework.tex#L208-L216)

Suggested replacement for the coordinates: let ω=exp(2πi/3). The normalized far vectors are (1,ω⁻ᵏ)/√2 for k=0,1,2, each with outcome probability 1/3. This follows by contracting the normalized k-th Fourier bra on the first subsystem of (|0,0⟩+|1,1⟩)/√2. Each distinct pair has squared overlap 1/4. Averaging their projectors gives I/2. The opposite Fourier convention just exchanges labels 1 and 2.

## 2. A control for the fixed §S7 join

Put Φ_z=(|0,0⟩+z|1,1⟩)/√2 for a phase z. Supply two independent links in the same physical frame. Compare experiment A with phases (1,1) to experiment B with phases (i,−i). For squared input fidelity the conjugated phase product enters: F=|1+conj(z)w|²/4. This gives F=1 in A and F=0 in B.

Project the two qutrits onto (|0,0⟩+|1,1⟩+|2,2⟩)/√3, as in §S7. The surviving unnormalized far ket is (|0,0⟩+zw|1,1⟩)/√12. The ordinary phase product zw is +1 in both experiments. Both therefore give the same laboratory success probability 1/6 and the same conditional state of the far pair. Even a complete measurement of that successful output cannot distinguish these particular preparations. Any unchanged independent spectator factors out. This is a control for using the fixed join to infer the fidelity of variable inputs. [Pinned Alpha supplement, §S7](https://github.com/physical-superintelligence/chain-theory/blob/a28db8998bce5bd5ef11195c05f13c86cd9dac5c/papers/alpha/supplement.tex#L288-L295)

## Reproduce

The enclosed Python 3 script uses only the standard library. In the extracted directory run:

    python -I -B verify.py

The script calculates the far amplitudes directly from the input kets, checks the three distinct overlaps and the far marginal, and tests the phase pair against a third preparation with a different far output. These are analytic examples verified by arithmetic.
