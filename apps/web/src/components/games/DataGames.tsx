"use client";

import { SequenceGame, SortGame } from "./engines";

type P = { back: string };

/** G10 C08: what makes something alive, and the seven life processes. */
export function LifeCheck({ back }: P) {
  return <SortGame slug="life-check" back={back} rounds={[
    { id: "alive", bins: ["living", "nonLiving"], items: [
      ["mango", "living"], ["mushroom", "living"], ["bacteria", "living"], ["seed", "living"], ["cow", "living"],
      ["fire", "nonLiving"], ["robot", "nonLiving"], ["crystal", "nonLiving"], ["car", "nonLiving"], ["cloud", "nonLiving"],
    ] },
    { id: "traits", bins: ["nutrition", "respiration", "excretion", "growth", "reproduction", "sensitivity", "movement"], items: [
      ["leaves", "nutrition"], ["glucose", "respiration"], ["urea", "excretion"], ["seedling", "growth"], ["kittens", "reproduction"],
      ["mimosa", "sensitivity"], ["fish", "movement"], ["sunflower", "sensitivity"], ["sweat", "excretion"],
    ] },
  ]} />;
}

/** G11 C03: choosing a separation method. */
export function SeparationStation({ back }: P) {
  return <SortGame slug="separation-station" back={back} rounds={[
    { id: "basic", bins: ["filtration", "evaporation", "distillation", "magnet"], items: [
      ["sandWater", "filtration"], ["saltWater", "evaporation"], ["seaToPure", "distillation"], ["ironSulfur", "magnet"],
      ["teaLeaves", "filtration"], ["saltern", "evaporation"],
    ] },
    { id: "advanced", bins: ["chromatography", "funnel", "fractional", "crystallisation"], items: [
      ["inkDyes", "chromatography"], ["oilWater", "funnel"], ["ethanolWater", "fractional"], ["copperSulfate", "crystallisation"],
      ["leafPigments", "chromatography"], ["crudeOil", "fractional"],
    ] },
  ]} />;
}

/** G11 C06: journeys through the body. */
export function BodyJourney({ back }: P) {
  return <SequenceGame slug="body-journey" back={back} rounds={[
    { id: "food", steps: ["mouth", "oesophagus", "stomach", "smallIntestine", "largeIntestine", "rectum", "anus"] },
    { id: "blood", steps: ["venaCava", "rightAtrium", "rightVentricle", "pulmonaryArtery", "lungs", "pulmonaryVein", "leftAtrium", "leftVentricle", "aorta"] },
    { id: "air", steps: ["nose", "trachea", "bronchus", "bronchiole", "alveolus"] },
    { id: "reflex", steps: ["receptor", "sensory", "relay", "motor", "effector"] },
  ]} />;
}

/** G11 C15: food chains and the flow of energy. */
export function FoodWeb({ back }: P) {
  return <SequenceGame slug="food-web" back={back} rounds={[
    { id: "land", steps: ["grass", "grasshopper", "frog", "snake", "eagle"] },
    { id: "pond", steps: ["algae", "waterFlea", "smallFish", "kingfisher"] },
    { id: "energy", steps: ["sun", "producer", "primary", "secondary", "tertiary"] },
  ]} />;
}
