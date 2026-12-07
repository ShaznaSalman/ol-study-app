"use client";

import type { GameSlug } from "@/lib/games";
import { AtomBuilder } from "./AtomBuilder";
import { FlowerParts, FoodTests, KeyQuest, Pondweed } from "./BioGames";
import { CarbonChains, MoleMachine } from "./ChemGames";
import { CellExplorer } from "./CellExplorer";
import { BodyJourney, FoodWeb, LifeCheck, SeparationStation } from "./DataGames";
import { ForceTrack } from "./ForceTrack";
import { PeaBreeder } from "./PeaBreeder";
import { CircuitBuilder, EnergySwing, HeatLab, PressureTank, WaveMaker } from "./PhysGames";
import { DiodeLab, MagnetCoil, PowerBill, RayLab } from "./PhysGames2";
import { ReactionLab } from "./ReactionLab";
import { Seesaw } from "./Seesaw";

const PLAYERS: Record<GameSlug, (p: { back: string }) => React.ReactNode> = {
  "reaction-lab": ReactionLab, "atom-builder": AtomBuilder, "mole-machine": MoleMachine, "carbon-chains": CarbonChains,
  "separation-station": SeparationStation,
  "force-track": ForceTrack, seesaw: Seesaw, "pressure-tank": PressureTank, "energy-swing": EnergySwing,
  "circuit-builder": CircuitBuilder, "wave-maker": WaveMaker, "ray-lab": RayLab, "heat-lab": HeatLab,
  "power-bill": PowerBill, "diode-lab": DiodeLab, "magnet-coil": MagnetCoil,
  "cell-explorer": CellExplorer, "pea-breeder": PeaBreeder, "food-tests": FoodTests, "life-check": LifeCheck,
  "key-quest": KeyQuest, "flower-parts": FlowerParts, pondweed: Pondweed, "body-journey": BodyJourney, "food-web": FoodWeb,
};

/** Runs one game; `back` is the games list it was opened from. */
export function GamePlayer({ slug, back }: { slug: GameSlug; back: string }) {
  const Player = PLAYERS[slug];
  return <Player back={back} />;
}
