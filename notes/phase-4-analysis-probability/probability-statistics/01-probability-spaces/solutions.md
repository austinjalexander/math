# Events, axioms and counting — separate solutions

Open after attempting the relevant work. This file contains the exit-test key; keep it closed during assessment. All examples are mathematical models, not experimental results.

## 1

$\Omega=\{T,R,A\}$; not transmitted is $\{R,A\}$.

**Check.** This event and $\{T\}$ are disjoint and cover the stipulated model.

## 2

$E\cup F=\{2,4,5,6\}$, $E\cap F=\{4,6\}$, $E^c=\{1,3,5\}$.

**Check.** Union size is $3+3-2=4$; $E$ and its complement contain six outcomes altogether.

## 3

The first law is valid: each singleton weight is nonnegative and $0.50+0.30+0.20=1$; assigning event probabilities by summing singleton weights guarantees disjoint additivity. The second fails normalization: $0.55+0.30+0.25=1.10$.

**Check.** The invalid law would assign the entire sample space probability greater than one.

## 4

Normalization and additivity for the disjoint partition $T,T^c$ give $P(T^c)=1-0.28=0.72$.

**Check.** $0.28+0.72=1$.

## 5

Disjoint additivity gives $0.17+0.23=0.40$. There is no overlap to subtract.

**Check.** The complement has probability $0.60$, and the two total one.

## 6

$P(E\cup F)=0.55+0.40-0.15=0.80$; neither has probability $1-0.80=0.20$.

**Check.** The disjoint categories only $E$, only $F$, both, neither have probabilities $0.40,0.25,0.15,0.20$; their sum is one.

## 7

An outcome is an ordered triple (source, filter, mode). Every partial choice has the specified continuations, giving $4\times3\times2=24$ configurations.

**Check.** Each of four sources has six filter/mode combinations; $6+6+6+6=24$.

## 8

There are four first choices and three remaining second choices: $4\times3=12$. The first filter cannot be reused.

**Check.** List three successors for each of four initial filters. Every ordered pair occurs once.

## 9

Count branches separately: $3+2=5$. The product $2\times3$ assumes three continuations for both sources and invents one invalid pair.

**Check.** Enumeration is $(U,1),(U,2),(U,3),(V,1),(V,2)$.

## 10

Equal likelihood is missing. For example, $P(\text{pass})=0.80$ and $P(\text{fail})=0.20$ is a valid law on the two labels.

**Check.** Both weights are nonnegative and total one; two possible labels impose no equality requirement.

## 11

Disjointness gives $P(E\cap F)=0$. Independence would require $P(E)P(F)=0.20\times0.30=0.06$. These differ, so the events are not independent.

**Check.** If $E$ occurs, the stipulated disjoint event $F$ cannot occur, despite its positive unconditional probability.

## 12

Normalization: $0.40+0.25+0.15+0.20=1$. Include “both” in each detector's event: $P(D_1)=0.25+0.20=0.45$, $P(D_2)=0.15+0.20=0.35$. At least one is $0.45+0.35-0.20=0.60$.

**Check.** The complement gives $1-0.40=0.60$ independently.

## 13

The event consists of two disjoint settings, so its probability is $0.50+0.10=0.60$. The count ratio $2/4=0.50$ would require equal singleton weights, which this law does not have.

**Check.** The other two settings total $0.20+0.20=0.40$; event and complement total one.

## 14 — MIT Recitation 1, problem 3

Let $q$ be the probability of each odd face; each even face has weight $2q$. There are three of each, so $3q+3(2q)=1$, hence $q=1/9$. The law on faces 1 through 6 is $(1,2,1,2,1,2)/9$. The requested event probability is $1/9+2/9+1/9=4/9$.

**Check.** All weights are nonnegative, total $9/9$, and each even weight is twice each odd weight. The complementary faces have total $5/9$. This agrees with the [official solution](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec01_sol/), inspected December 1; the derivation here is independently written.

## 15 — optional

Since $P(E\cup F)\leq1$, the union formula yields $P(E)+P(F)-P(E\cap F)\leq1$. Rearrange to obtain the bound. Numerically, $0.70+0.60-1=0.30$.

**Check.** Intersection $0.30$ is attainable: only $E=0.40$, only $F=0.30$, both $=0.30$, neither $=0$. These categories total one and recover the given marginals.

## Exit-test key

One outcome is a triple $(S_i,F_j,M_k)$; $\Omega$ is the set of all such triples with $i=1,2,3$, $j=1,2$, $k=1,2,3,4$. Its size is $3\times2\times4=24$. Fixing source and filter leaves four modes, so $|A|=4$. Fixing mode leaves six source/filter pairs, so $|B|=6$. Fixing all three leaves $|A\cap B|=1$.

Uniformity gives $P(A\cup B)=(4+6-1)/24=9/24=3/8$. Subtraction removes the intersection's duplicate count. Normalization and additivity on the disjoint union/complement give $P((A\cup B)^c)=1-3/8=5/8$. Without uniform selection, sum actual singleton weights instead; the configuration counts alone remain valid.

**Check.** Directly count neither: modes other than $M_1$ give three possibilities, and source/filter pairs other than $(S_1,F_2)$ give five, hence $3\times5=15$ configurations. Its probability is $15/24=5/8$; union and complement counts total 24.

Pass criteria: all essential model/count/probability/justification components correct with reasoning within 15 minutes under the stated conditions. This threshold and time limit are local, not MIT standards. Record errors, corrected work and a fresh equivalent retest after exposure; do not infer an unaided pass from this checked key.
