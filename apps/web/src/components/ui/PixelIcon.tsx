/**
 * 12×12 pixel-art icons, drawn to match the guides' sprites. Each row is a string: one character per pixel,
 * "." is transparent and any other letter is a colour from PALETTE. Rendered as crisp SVG squares, so they stay
 * sharp at any size.
 */
const PALETTE: Record<string, string> = {
  k: "#1b2433", W: "#f4f1e8", R: "#e04a3a", B: "#3b82c4", Y: "#f5c542", O: "#d9902f", D: "#8b5a2b",
  G: "#3fa34d", C: "#2f6b4a", V: "#7c5cc4", P: "#f59ab5", M: "#b8c2cc", T: "#e8c79a", g: "#4b5563",
  H: "#5b3a1e", S: "#f2c79c",
};

const ICONS = {
  home: [
    ".....kk.....", "....kRRk....", "...kRRRRk...", "..kRRRRRRk..", ".kRRRRRRRRk.", "kkkkkkkkkkkk",
    ".kWWWWWWWWk.", ".kWBBWWDDWk.", ".kWBBWWDDWk.", ".kWWWWWDDWk.", ".kWWWWWDDWk.", ".kkkkkkkkkk.",
  ],
  pencil: [
    ".........kk.", "........kPPk", ".......kMMPk", "......kYYMk.", ".....kYYYk..", "....kYYYk...",
    "...kYYYk....", "..kYYYk.....", ".kTTYk......", ".kTTk.......", "kgTk........", "kkk.........",
  ],
  chart: [
    "k...........", "k........GG.", "k........GG.", "k........GG.", "k.....BB.GG.", "k.....BB.GG.",
    "k.....BB.GG.", "k..RR.BB.GG.", "k..RR.BB.GG.", "k..RR.BB.GG.", "k..RR.BB.GG.", "kkkkkkkkkkkk",
  ],
  calendar: [
    "..k.....k...", "kkRkkkkkRkkk", "kRRRRRRRRRRk", "kRRRRRRRRRRk", "kkkkkkkkkkkk", "kWWWWWWWWWWk",
    "kWkWWkWWkWWk", "kWWWWWWWWWWk", "kWkWWkWWBBWk", "kWWWWWWWBBWk", "kWWWWWWWWWWk", "kkkkkkkkkkkk",
  ],
  person: [
    "....kkkk....", "...kHHHHk...", "..kHSSSSHk..", "..kSkSSkSk..", "..kSSSSSSk..", "...kSSSSk...",
    "....kkkk....", "..kkBBBBkk..", ".kBBBBBBBBk.", ".kBBBBBBBBk.", ".kBBBBBBBBk.", ".kkkkkkkkkk.",
  ],
  timer: [
    "....kRRk....", ".....kk.....", "...kkkkkk...", "..kWWWWWWk..", ".kWWWkWWWWk.", ".kWWWkWWWWk.",
    ".kWWWkkkWWk.", ".kWWWWWWWWk.", ".kWWWWWWWWk.", "..kWWWWWWk..", "...kkkkkk...", "............",
  ],
  notebook: [
    "..kkkkkkkkk.", ".kkYYYYYYYYk", "..kYkkkkkYYk", ".kkYYYYYYYYk", "..kYkkkkkYYk", ".kkYYYYYYYYk",
    "..kYkkkkYYYk", ".kkYYYYYYYYk", "..kYYYYYYYYk", ".kkYYYYYRRYk", "..kYYYYYRRYk", "..kkkkkkkkkk",
  ],
  folder: [
    "............", ".kkkk.......", "kOOOOk......", "kOOOOkkkkkk.", "kOWWWWWWWWOk", "kYYYYYYYYYYk",
    "kYYYYYYYYYYk", "kYYYYYYYYYYk", "kYYYYYYYYYYk", "kYYYYYYYYYYk", "kkkkkkkkkkkk", "............",
  ],
  // Three wide spines with gold bands, so the colours still read on a dark background.
  books: [
    "............", "kkkk........", "kRRkkkkk....", "kRRkkGGkkkkk", "kYYkkGGkkBBk", "kRRkkWWkkBBk",
    "kRRkkGGkkWWk", "kRRkkGGkkBBk", "kYYkkGGkkBBk", "kRRkkGGkkBBk", "kkkkkkkkkkkk", "............",
  ],
  trophy: [
    "..kkkkkkkk..", "kkkYYYYYYkkk", "kYkYYWYYYkYk", "kYkYYWYYYkYk", ".kkYYYYYYkk.", "...kYYYYk...",
    "....kYYk....", ".....kk.....", "....kYYk....", "...kkkkkk...", "...kDDDDk...", "...kkkkkk...",
  ],
  gamepad: [
    "............", "............", ".kkkkkkkkkk.", "kVVVVVVVVVVk", "kVVkVVVVYVVk", "kVkkkVVYVYVk",
    "kVVkVVVVYVVk", "kVVVVVVVVVVk", "kVVVkkkkVVVk", ".kkk....kkk.", "............", "............",
  ],
  board: [
    "kkkkkkkkkkkk", "kCCCCCCCCCCk", "kCWWCCCCCCCk", "kCCCWWWCCCCk", "kCCCCCCCWWCk", "kCCCCCCCCCCk",
    "kkkkkkkkkkkk", "....D..D....", "...D....D...", "..D......D..", "............", "............",
  ],
} as const;

export type PixelIconName = keyof typeof ICONS;

export function PixelIcon({ name, size = 24, className = "" }: { name: PixelIconName; size?: number; className?: string }) {
  const rects: React.ReactNode[] = [];
  ICONS[name].forEach((row, y) => {
    for (let x = 0; x < row.length; x++) {
      const c = PALETTE[row[x]];
      if (c) rects.push(<rect key={`${x}-${y}`} x={x} y={y} width="1" height="1" fill={c} />);
    }
  });
  return (
    <svg viewBox="0 0 12 12" width={size} height={size} shapeRendering="crispEdges" aria-hidden="true" focusable="false"
      className={`shrink-0 ${className}`}>
      {rects}
    </svg>
  );
}
