"use client";

import { useRef, useState } from "react";

export default function PanelResizeHandle({ label, value, min, max, direction = 1, onChange }: {
  label: string; value: number; min: number; max: number; direction?: 1 | -1; onChange: (width: number) => void;
}) {
  const drag = useRef<{ x: number; value: number } | null>(null);
  const [active, setActive] = useState(false);
  const change = (width: number) => onChange(Math.round(Math.min(max, Math.max(min, width))));
  return <div className="sg-panel-resizer" role="separator" aria-orientation="vertical" aria-label={label}
    aria-valuemin={min} aria-valuemax={max} aria-valuenow={value} aria-valuetext={`${value} 像素`}
    tabIndex={0} data-dragging={active} title={`${label}；可拖动或使用左右方向键`}
    onPointerDown={event => { if (event.button !== 0) return; drag.current = { x: event.clientX, value }; setActive(true); event.currentTarget.setPointerCapture(event.pointerId); event.preventDefault(); }}
    onPointerMove={event => { if (drag.current) change(drag.current.value + direction * (event.clientX - drag.current.x)); }}
    onPointerUp={event => { drag.current = null; setActive(false); if (event.currentTarget.hasPointerCapture(event.pointerId)) event.currentTarget.releasePointerCapture(event.pointerId); }}
    onPointerCancel={() => { drag.current = null; setActive(false); }}
    onLostPointerCapture={() => { drag.current = null; setActive(false); }}
    onKeyDown={event => { if (event.key === "ArrowLeft" || event.key === "ArrowRight") { event.preventDefault(); change(value + (event.key === "ArrowRight" ? 16 : -16) * direction); } else if (event.key === "Home" || event.key === "End") { event.preventDefault(); change(event.key === "Home" ? min : max); } }}><span aria-hidden="true" /></div>;
}
