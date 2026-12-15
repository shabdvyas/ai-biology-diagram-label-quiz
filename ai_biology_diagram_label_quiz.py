"""AI Biology Diagram Label Quiz."""
from dataclasses import dataclass
@dataclass
class Label:
    name: str; clue: str; function: str
@dataclass
class Diagram:
    title: str; labels: list
DIAGRAMS=[
 Diagram("Plant Cell",[
   Label("Nucleus","Round control centre","Controls activities, holds DNA"),
   Label("Chloroplast","Green oval with stacks","Site of photosynthesis"),
   Label("Cell Wall","Rigid outer boundary","Supports and protects cell"),
   Label("Vacuole","Large central sac","Stores water, keeps cell turgid"),
   Label("Mitochondria","Bean-shaped, folded lining","Releases energy by respiration")]),
 Diagram("Human Heart",[
   Label("Left Ventricle","Thick-walled lower chamber","Pumps oxygenated blood to body"),
   Label("Right Atrium","Upper chamber, body blood","Receives deoxygenated blood"),
   Label("Aorta","Largest artery arching from top","Carries blood to body"),
   Label("Vena Cava","Large vein entering right side","Brings blood from body"),
   Label("Septum","Wall dividing left and right","Separates oxygenated/deoxygenated blood")]),
 Diagram("Leaf Structure",[
   Label("Stomata","Tiny pores on lower surface","Gas exchange and transpiration"),
   Label("Xylem","Vessels in the vein","Transports water from roots"),
   Label("Phloem","Vessels beside xylem","Transports food from leaves"),
   Label("Palisade Cells","Tall cells near top","Main site of photosynthesis"),
   Label("Cuticle","Waxy top layer","Reduces water loss")])]
class Quiz:
    def __init__(self,diagram): self.diagram=diagram; self.results=[]
    def hint(self,index): return self.diagram.labels[index].clue
    def ask_all(self,answers):
        for label,ans in zip(self.diagram.labels,answers):
            self.results.append((label,ans,ans.strip().lower()==label.name.lower()))
        return self.results
    def score(self): return sum(1 for _,_,ok in self.results if ok),len(self.results)
    def grade(self):
        got,total=self.score(); pct=got/total*100
        return "A" if pct>=90 else "B" if pct>=70 else "C" if pct>=50 else "Revise"
    def report(self):
        print(f"\n--- {self.diagram.title} ---")
        for label,ans,ok in self.results:
            print(f"{'CORRECT' if ok else 'WRONG  '} clue: {label.clue}")
            print(f"   your answer: {ans} | correct: {label.name} - {label.function}")
        got,total=self.score(); print(f"Score: {got}/{total} ({round(got/total*100)}%) Grade {self.grade()}")
        wrong=[l.name for l,_,ok in self.results if not ok]
        if wrong: print("Revise these labels:",", ".join(wrong))
        return got,total
if __name__=="__main__":
    print("=== AI Biology Diagram Label Quiz ===")
    demo={"Plant Cell":["Nucleus","Chloroplast","Cell Membrane","Vacuole","Mitochondria"],
          "Human Heart":["Left Ventricle","Right Atrium","Aorta","Vena Cava","Septum"],
          "Leaf Structure":["Stomata","Phloem","Xylem","Palisade Cells","Cuticle"]}
    tg=tq=0
    for d in DIAGRAMS:
        q=Quiz(d); q.ask_all(demo[d.title]); g,t=q.report(); tg+=g; tq+=t
    print(f"\nOverall: {tg}/{tq} = {round(tg/tq*100)}%")

# ---------------------------------------------------------------------------
# Learning notes
# ---------------------------------------------------------------------------
# This project is intentionally pure standard-library Python so it runs
# anywhere with Python 3.x and no pip installs.
#
# Ideas to extend it:
#   1. Replace the built-in demo data with your own school examples.
#   2. Add input() prompts to turn the demo into an interactive tool.
#   3. Save results to a text or JSON file for revision notes.
#   4. Add unit tests for the core calculation / logic functions.
#   5. Build a small menu that lets the user choose a mode.
#
# Concepts practised here:
#   - Classes and dataclasses for clean data modelling
#   - Functions with a single clear responsibility
#   - List/dict comprehensions and formatted string output
#   - Deterministic demo data so output is reproducible
#
#
# Study tip: read the code top to bottom once, then change one
# demo value and predict the new output before running it again.
# Predicting output is one of the fastest ways to learn Python.
#
# Common beginner mistakes to watch for:
#   - Forgetting a colon after def / class / if / for lines
#   - Mixing tabs and spaces for indentation
#   - Using a variable before assigning it a value
#   - Forgetting parentheses when calling a function
#
# If you get an error, read the last line of the traceback first:
# it names the error type, and the line number points to the cause.
# Fix one error at a time and re-run after each small change.
#
# Keep experimenting - small daily projects build real skill.
# Author: Shabd Vyas - AI Engineer (https://shabdvyas.in)
# ---------------------------------------------------------------------------
