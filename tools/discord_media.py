#!/usr/bin/env python3
"""Convert media/discord/* (raw Discord downloads) into web mp4 + poster under
images/sims/<topic>/ and write _sims_<topic>_extra.md video grids.

Requires ffmpeg on PATH. Run from the repo root:  python3 tools/discord_media.py
"""
import os
import subprocess
import sys

SRC = "media/discord"
CREDIT = {
    "Raul_Rubio": "R. Rubio", "jose_torres": "J. Torres", "gerard_villalta": "G. Villalta",
    "Antonella": "Antonella", "Abril_Bertran": "A. Bertran", "JD": "J. Díaz-Avalos",
}

# (relative source path, topic, caption, author key or "")
ITEMS = [
    # multistable / bistable metamaterials
    ("DM_Raul/2026-10-30_metamat.mp4", "multistable", "Multistable metamaterial", "Raul_Rubio"),
    ("DM_Raul/2026-10-30_metamat2.mp4", "multistable", "Multistable metamaterial", "Raul_Rubio"),
    ("DM_Raul/2026-10-30_metamat3.mp4", "multistable", "Multistable metamaterial", "Raul_Rubio"),
    ("DM_Raul/2024-07-29_metamaterial.gif", "multistable", "Metamaterial deformation", ""),
    ("DM_Raul/2026-11-04_chen1_r1_open.gif", "multistable", "Bistable cell, opening path", ""),
    ("DM_Raul/2026-11-05_image-1793867324932.gif", "multistable", "Bistable cell transition", ""),
    ("DM_Raul/2026-11-05_image-1793867556806.gif", "multistable", "Bistable cell transition", ""),
    ("Cambalache/2026-11-07_frame1_ClampedBottomPunch_r1_barrier_open.gif", "multistable", "Clamped punch, energy barrier", ""),
    ("Cambalache/2026-11-07_image-1794035979874.gif", "multistable", "Snap-through transition", ""),
    ("Cambalache/2026-11-07_image-1794046278703.gif", "multistable", "Snap-through transition", ""),
    ("Cambalache/2026-11-07_image-1794057289310.gif", "multistable", "Snap-through transition", ""),
    ("Cambalache/2026-11-07_image-1794058733224.gif", "multistable", "Snap-through transition", ""),
    ("Coordinacio/2023-06-30_11_metamat_case2_0.7_grid.mp4", "multistable", "Metamaterial optimization", ""),
    ("Flexion/2026-07-14_Screencast_from_14.07.2026_100041.webm", "multistable", "Hyperelastic shape optimization", "JD"),
    # architected materials / fracture
    ("DM_Gerard/2023-11-23_PF.gif", "materials", "Phase-field fracture", "gerard_villalta"),
    ("CAMMS/2025-02-20_microFracture1.mp4", "materials", "Micro-fracture", "gerard_villalta"),
    ("CAMMS/2026-12-10_crack.gif", "materials", "Crack propagation", "gerard_villalta"),
    # multiscale / domain decomposition / dehomogenization
    ("DM_Raul/2024-02-14_test_DN.avi", "multiscale", "Dirichlet-Neumann domain decomposition", "Raul_Rubio"),
    ("DM_Raul/2024-02-27_test_NN.avi", "multiscale", "Neumann-Neumann domain decomposition", "Raul_Rubio"),
    ("DM_Raul/2024-02-27_test_NN_neu.avi", "multiscale", "Neumann-Neumann, Neumann step", "Raul_Rubio"),
    ("DM_Raul/2024-02-27_test_NN_dir_neu.avi", "multiscale", "Neumann-Neumann, Dirichlet and Neumann steps", "Raul_Rubio"),
    ("DM_Raul/2024-05-13_Gauss-Seidel-EIFEM.avi", "multiscale", "Gauss-Seidel with EIFEM", "Raul_Rubio"),
    ("DM_Raul/2024-11-26_auxeticCG_30_5.avi", "multiscale", "Auxetic 30x5, CG", "Raul_Rubio"),
    ("DM_Raul/2024-11-26_auxeticCGNew.avi", "multiscale", "Auxetic, EIFEM-preconditioned CG", "Raul_Rubio"),
    ("DM_Raul/2024-11-26_auxeticCGNew_30_5.avi", "multiscale", "Auxetic 30x5, EIFEM-preconditioned CG", "Raul_Rubio"),
    ("DM_Raul/2024-11-27_auxeticCG_ilu_30_5.avi", "multiscale", "Auxetic 30x5, ILU-preconditioned CG", "Raul_Rubio"),
    ("DM_Raul/2024-12-16_auxetic_20_5.avi", "multiscale", "Auxetic 20x5", "Raul_Rubio"),
    ("DM_Raul/2025-05-13_auxetic.avi", "multiscale", "Auxetic structure", "Raul_Rubio"),
    ("DM_Raul/2026-02-04_test1.gif", "multiscale", "Reduced-order test", "Raul_Rubio"),
    ("DM_Jose/2026-10-15_tutorial_8_cantilever_oriented_lattice_optimisation.gif", "multiscale", "Cantilever, oriented lattice", "jose_torres"),
    ("DM_Jose/2026-11-13_tutorial_15_cantilever_dehomogenised_cross_fitted_optimisation_optimisation.gif", "multiscale", "Cantilever, dehomogenized cross", "jose_torres"),
    ("DM_Jose/2026-12-02_tutorial_18_cantilever_orthotropic_cross_fitted_optimisation_optimisation.gif", "multiscale", "Cantilever, orthotropic cross", "jose_torres"),
    ("DM_Jose/2026-12-03_tutorial_20_wrench_orthotropic_cross_fitted_optimisation_optimisation.gif", "multiscale", "Wrench, orthotropic cross", "jose_torres"),
    # topology / shape optimization
    ("Swan/2026-02-04_GIF_LevelSet_45_45_3D.gif", "topopt", "3D level-set optimization", ""),
    ("DM_Abril/2026-02-05_GIF_LevelSet_Standard_0_3D.gif", "topopt", "3D level-set optimization", "Abril_Bertran"),
    ("DM_Abril/2026-03-09_WhatsApp_Video_2026-03-09_at_11.47.55.mp4", "topopt", "First optimized design", "Abril_Bertran"),
    ("DM_Abril/2026-03-09_WhatsApp_Video_2026-03-09_at_11.46.18.mp4", "topopt", "Latest optimized design", "Abril_Bertran"),
    ("DM_Abril/2026-03-09_WhatsApp_Video_2026-03-09_at_11.47.33.mp4", "topopt", "Part sent to 3D printing", "Abril_Bertran"),
    ("DM_Gerard/2024-03-26_Lshape.gif", "topopt", "L-shape", "gerard_villalta"),
    ("DM_Gerard/2025-04-23_BridgeShape.gif", "topopt", "3D bridge", ""),
    ("DM_Jose/2025-10-28_IsoDensity.gif", "topopt", "Isotropic, density", "jose_torres"),
    ("DM_Jose/2025-10-28_AniDensity.gif", "topopt", "Anisotropic, density", "jose_torres"),
    ("DM_Jose/2025-10-28_IsoLevelSet.gif", "topopt", "Isotropic, level set", "jose_torres"),
    ("DM_Jose/2025-10-28_AniLevelSet.gif", "topopt", "Anisotropic, level set", "jose_torres"),
    ("DM_Jose/2025-10-28_VerticalCantLS.gif", "topopt", "Vertical cantilever, level set", "jose_torres"),
    ("DM_Jose/2025-10-24_Prova.gif", "topopt", "Level-set test", "jose_torres"),
    ("DM_Jose/2025-10-26_ProvaGripperLevelSetSegment.gif", "topopt", "Gripper, level set", ""),
    ("DM_Jose/2023-04-05_romeCase111.gif", "topopt", "Density-based case", "jose_torres"),
    ("DM_Jose/2023-04-05_ISOromeCase112.gif", "topopt", "Density-based case, isotropic", "jose_torres"),
    ("DM_Jose/2023-06-01_animation.mp4", "topopt", "Optimization history", "jose_torres"),
    ("DM_Jose/2023-06-01_animation1.mp4", "topopt", "Optimization history", "jose_torres"),
    ("DM_Jose/2023-07-06_Grabacion_de_pantalla_desde_06-07-23_212540.webm", "topopt", "Optimization run", "jose_torres"),
    ("DM_Jose/2024-01-16_VIDEO-2024-01-16-20-20-23.mp4", "topopt", "Optimization run", ""),
    ("DM_Jose/2024-09-28_simpall3d.avi", "topopt", "3D SIMP-ALL", "jose_torres"),
    ("DM_Jose/2025-11-17_ShapeOpt.avi", "topopt", "Shape optimization", "jose_torres"),
    ("DM_Jose/2026-03-12_Cantilever.avi", "topopt", "Cantilever", "jose_torres"),
    ("DM_Jose/2026-03-12_VideoLinear.avi", "topopt", "Linear elements", "jose_torres"),
    ("DM_Jose/2026-03-12_Quadratic.avi", "topopt", "Quadratic elements", "jose_torres"),
    ("CAMMS/2023-03-22_CompliExample.mp4", "topopt", "Compliance minimization", "jose_torres"),
    ("CAMMS/2023-03-22_IsoExample.mp4", "topopt", "Isotropic example", "jose_torres"),
    ("CAMMS/2023-03-22_AniExample.mp4", "topopt", "Anisotropic example", "jose_torres"),
    ("CAMMS/2026-09-08_optimization.gif", "topopt", "Optimization", "jose_torres"),
    ("CAMMS/2026-09-08_optimization_monitor.gif", "topopt", "Optimization monitor", "jose_torres"),
    ("CAMMS/2024-11-27_VIDEO-2024-11-27-11-33-10.mp4", "topopt", "Simulation", ""),
    ("CAMMS/2024-11-27_VIDEO-2024-11-27-11-58-17.mp4", "topopt", "Simulation", ""),
    ("CAMMS/2026-07-08_Screencast_from_2026-07-08_16-13-18.webm", "topopt", "Simulation", "Antonella"),
    ("CAMMS/2026-10-13_Screencast_from_2026-10-13_16-58-13.webm", "topopt", "Simulation", "Antonella"),
    ("CAMMS/2026-10-19_20261019-1613-30.1043941.mp4", "topopt", "Simulation", "Antonella"),
    ("CAMMS/2026-10-20_97154496-4654-4270-9A76-D0119C693039.mov", "topopt", "Simulation", "Antonella"),
    ("Coordinacio/2023-06-30_02_normal_vertical_plate_NS_0.85_grid.mp4", "topopt", "Vertical plate", ""),
    ("Coordinacio/2023-06-30_04_normal_diagonal_NS_0.85_grid.mp4", "topopt", "Diagonal plate", ""),
    ("Coordinacio/2024-12-02_Video_E_rapid.mp4", "topopt", "First simulations of the part", ""),
    ("Cambalache/2025-10-31_Circle.gif", "topopt", "Circle", ""),
    ("Cambalache/2025-07-06_VIDEO-2025-06-29-16-52-23.mov", "topopt", "Simulation", ""),
]


def slug(path):
    base = os.path.splitext(os.path.basename(path))[0]
    return "".join(c if c.isalnum() or c in "-_" else "-" for c in base).lower()


def convert(src, dst_mp4, dst_jpg):
    vf = "scale='min(720,iw)':-2:flags=lanczos,fps='min(25,source_fps)',format=yuv420p"
    vf = "scale='min(720,iw)':-2:flags=lanczos,format=yuv420p,pad=ceil(iw/2)*2:ceil(ih/2)*2"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an", "-vf", vf,
                    "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-r", "25",
                    "-movflags", "+faststart", dst_mp4], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.5", "-i", dst_mp4,
                    "-frames:v", "1", "-q:v", "4", dst_jpg], check=True)


def main():
    grids = {}
    for rel, topic, caption, who in ITEMS:
        src = os.path.join(SRC, rel)
        if not os.path.exists(src):
            print("missing", src, file=sys.stderr)
            continue
        outdir = os.path.join("images", "sims", topic, "lab")
        os.makedirs(outdir, exist_ok=True)
        s = slug(rel)
        mp4, jpg = os.path.join(outdir, s + ".mp4"), os.path.join(outdir, s + ".jpg")
        if not os.path.exists(mp4):
            convert(src, mp4, jpg)
        cap = caption + (f" ({CREDIT[who]})" if who else "")
        grids.setdefault(topic, []).append(
            f'<figure><video src="{mp4}" poster="{jpg}" autoplay loop muted playsinline '
            f'preload="none"></video><figcaption>{cap}</figcaption></figure>')
    for topic, figs in grids.items():
        with open(f"_sims_{topic}_lab.md", "w") as f:
            f.write("```{=html}\n<div class=\"sim-grid\">\n" + "\n".join(figs) + "\n</div>\n```\n")
        print(topic, len(figs))


if __name__ == "__main__":
    main()
