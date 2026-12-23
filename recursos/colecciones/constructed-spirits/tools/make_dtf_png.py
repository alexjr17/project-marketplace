"""Convert solid-background flat spot-ink artwork into crisp DTF transparent PNG.

Removes the background color cleanly with hard binary alpha (0 or 255) so DTF
printers do not produce a white underbase halo on semi-transparent edges.
Uses line-segment projection from bg_rgb -> ink_rgb so anti-aliased neutral
edge pixels between bone white and black are NEVER misclassified as a green/blue
chromatic spot ink.
"""
import argparse
import numpy as np
from PIL import Image


def hex_to_rgb(h: str) -> np.ndarray:
    h = h.strip().lstrip("#")
    return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], dtype=np.float32)


def process_image(
    src_path: str,
    dst_path: str,
    bg_hex: str,
    ink_hexes: list[str],
    alpha_cutoff: float = 0.48,
    snap_inks: bool = True,
) -> dict:
    img = Image.open(src_path).convert("RGB")
    arr = np.asarray(img, dtype=np.float32)
    h, w, _ = arr.shape

    bg_rgb = hex_to_rgb(bg_hex)
    inks_rgb = np.stack([hex_to_rgb(x) for x in ink_hexes], axis=0)  # (K, 3)

    # For each pixel and each ink k, project (pixel - bg) onto segment (ink_k - bg).
    # If a pixel is an anti-aliased mix bg + a*(ink_k - bg), the perpendicular
    # residual is ~0 and t gives the exact coverage alpha a in [0, 1].
    p = arr - bg_rgb[None, None, :]  # (H, W, 3)
    k_vecs = inks_rgb - bg_rgb[None, :]  # (K, 3)
    k_norm2 = np.sum(k_vecs ** 2, axis=1)  # (K,)

    dot = np.einsum("hwc,kc->hwk", p, k_vecs)  # (H, W, K)
    t = np.clip(dot / np.maximum(k_norm2[None, None, :], 1e-6), 0.0, 1.0)
    proj = t[:, :, :, None] * k_vecs[None, None, :, :]  # (H, W, K, 3)
    resid = np.linalg.norm(p[:, :, None, :] - proj, axis=3)  # (H, W, K)

    best_k = np.argmin(resid, axis=2)  # (H, W)
    best_t = np.take_along_axis(t, best_k[:, :, None], axis=2)[:, :, 0]

    # Foreground mask based on estimated coverage along the matched ink segment.
    is_fg = best_t >= alpha_cutoff

    out = np.zeros((h, w, 4), dtype=np.uint8)
    if snap_inks:
        snapped = np.round(inks_rgb[best_k]).astype(np.uint8)
        out[is_fg, :3] = snapped[is_fg]
    else:
        out[is_fg, :3] = np.clip(np.round(arr[is_fg]), 0, 255).astype(np.uint8)
    out[is_fg, 3] = 255

    # Remove isolated 1-px speckles
    mask = is_fg.astype(np.uint8)
    padded = np.pad(mask, 1, mode="constant", constant_values=0)
    neighbors = (
        padded[:-2, :-2] + padded[:-2, 1:-1] + padded[:-2, 2:] +
        padded[1:-1, :-2] + padded[1:-1, 2:] +
        padded[2:, :-2] + padded[2:, 1:-1] + padded[2:, 2:]
    )
    speckle = is_fg & (neighbors == 0)
    out[speckle] = 0

    Image.fromarray(out, mode="RGBA").save(dst_path, "PNG", optimize=True)

    fg_count = int((out[:, :, 3] == 255).sum())
    bg_count = int((out[:, :, 3] == 0).sum())
    semi_count = int(((out[:, :, 3] > 0) & (out[:, :, 3] < 255)).sum())
    ink_counts = {}
    if snap_inks:
        for i, hx in enumerate(ink_hexes):
            ink_counts[hx] = int((is_fg & ~speckle & (best_k == i)).sum())

    return {
        "size": [w, h],
        "fg_pixels": fg_count,
        "bg_pixels": bg_count,
        "semi_transparent_pixels": semi_count,
        "ink_pixels": ink_counts,
        "fg_pct": round(100.0 * fg_count / (w * h), 2),
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src")
    p.add_argument("dst")
    p.add_argument("--bg", default="#000000")
    p.add_argument("--inks", nargs="+", required=True)
    p.add_argument("--alpha-cutoff", type=float, default=0.48)
    p.add_argument("--no-snap", action="store_true")
    args = p.parse_args()

    stats = process_image(
        args.src,
        args.dst,
        args.bg,
        args.inks,
        alpha_cutoff=args.alpha_cutoff,
        snap_inks=not args.no_snap,
    )
    print(stats)


if __name__ == "__main__":
    main()
