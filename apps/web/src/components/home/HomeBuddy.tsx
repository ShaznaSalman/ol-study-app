"use client";

import { useEffect, useState } from "react";
import { Buddy } from "@/components/mascot/Buddy";
import { useT } from "@/i18n/provider";
import { partOfDay } from "@/lib/buddies";

/** Today's visitor on Home, greeting the student for the time of day on their own clock. */
export function HomeBuddy() {
  const t = useT();
  const [part, setPart] = useState<ReturnType<typeof partOfDay> | null>(null);
  useEffect(() => { setPart(partOfDay()); }, []);
  return <Buddy place="home" say={part ? t(`buddy.greet.${part}`) : undefined} scale={0.62} />;
}
