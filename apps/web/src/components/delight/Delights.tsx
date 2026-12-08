"use client";

import { useEffect } from "react";
import { checkClock } from "@/lib/achievements";
import { BadgePopup } from "./BadgePopup";
import { FactPopup } from "./FactPopup";
import { MusicBox } from "./MusicBox";
import { Secret } from "./Secret";

/** The app-wide extras: badge popups, fun facts, music and the secret code. Mounted once in the signed-in layouts. */
export function Delights() {
  useEffect(() => { checkClock(); }, []);
  return (<><BadgePopup /><FactPopup /><MusicBox /><Secret /></>);
}
