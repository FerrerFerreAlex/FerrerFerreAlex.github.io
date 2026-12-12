```{=html}
<div class="stl-grid">
  <div class="stl-card" data-stl="images/stl/chair-03.stl"><img src="images/stl/chair-03.png" alt="Topology-optimized throne"><button>View in 3D</button><p><strong>Throne.</strong> 3D level-set topology optimization under seat and back loads (O. Trujillo, MSc thesis, Swan).</p></div>
  <div class="stl-card" data-stl="images/stl/cubechair-03.stl"><img src="images/stl/cubechair-03.png" alt="Optimal stool"><button>View in 3D</button><p><strong>Stool.</strong> Three-legged optimal topology emerging from a cube design domain.</p></div>
  <div class="stl-card" data-stl="images/stl/bicycle-02.stl"><img src="images/stl/bicycle-02.png" alt="Bicycle frame"><button>View in 3D</button><p><strong>Bicycle frame.</strong> Topology-optimized truss for a bicycle frame.</p></div>
  <div class="stl-card" data-stl="images/stl/cantilever3d-02.stl"><img src="images/stl/cantilever3d-02.png" alt="3D cantilever"><button>View in 3D</button><p><strong>3D cantilever.</strong> Shell-like optimal topology of the classical benchmark.</p></div>
  <div class="stl-card" data-stl="images/stl/micro-gripper-a.stl"><img src="images/stl/micro-gripper-a.png" alt="Compliant gripper"><button>View in 3D</button><p><strong>Compliant gripper.</strong> Printable mechanism designed by topology optimization.</p></div>
  <div class="stl-card" data-stl="images/stl/micro-inverter.stl"><img src="images/stl/micro-inverter.png" alt="Displacement inverter"><button>View in 3D</button><p><strong>Displacement inverter.</strong> Compliant mechanism with apparent negative stiffness.</p></div>
  <div class="stl-card" data-stl="images/stl/micro-cantilever.stl"><img src="images/stl/micro-cantilever.png" alt="High-resolution cantilever"><button>View in 3D</button><p><strong>High-resolution cantilever.</strong> Fine truss-like design (bachelor thesis, Swan).</p></div>
  <div class="stl-card" data-stl="images/stl/micro-metamaterial.stl"><img src="images/stl/micro-metamaterial.png" alt="Metamaterial unit cell"><button>View in 3D</button><p><strong>Metamaterial cell.</strong> Topology-optimized unit cell with four-fold symmetry.</p></div>
  <div class="stl-card" data-stl="images/stl/curvedbeam-3x3.stl"><img src="images/stl/curvedbeam-3x3.png" alt="Curved-beam bistable lattice"><button>View in 3D</button><p><strong>Bistable lattice.</strong> Print-ready 3×3 curved-beam lattice, the one in the photos above.</p></div>
  <div class="stl-card" data-stl="images/stl/n4-fig9-j2-r0-2-3d.stl"><img src="images/stl/n4-fig9-j2-r0-2-3d.png" alt="Energy-jump optimized cell"><button>View in 3D</button><p><strong>Multistable cell.</strong> Shape-optimized design with a prescribed energy jump (with P. Farrell and A. Paganini).</p></div>
</div>
<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
               "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/" } }
</script>
<script type="module">
import * as THREE from 'three';
import { STLLoader } from 'three/addons/loaders/STLLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
function view(card) {
  const url = card.dataset.stl;
  const box = document.createElement('div'); box.className = 'stl-canvas';
  box.innerHTML = '<span class="stl-loading">Loading 3D model…</span>';
  card.querySelector('img').replaceWith(box); card.querySelector('button').remove();
  const w = box.clientWidth, h = box.clientHeight;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)); renderer.setSize(w, h);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(35, w / h, 0.01, 1000);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x666666, 1.6));
  const dl = new THREE.DirectionalLight(0xffffff, 1.4); dl.position.set(2, 3, 4); scene.add(dl);
  new STLLoader().load(url, (geo) => {
    geo.computeVertexNormals(); geo.center(); geo.computeBoundingSphere();
    const r = geo.boundingSphere.radius;
    const mesh = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x009acd, metalness: 0.1, roughness: 0.55 }));
    scene.add(mesh);
    camera.position.set(r * 2.0, r * 1.5, r * 3.0); camera.near = r / 100; camera.far = r * 100; camera.updateProjectionMatrix();
    box.innerHTML = ''; box.appendChild(renderer.domElement);
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true; controls.autoRotate = true; controls.autoRotateSpeed = 1.2;
    renderer.domElement.addEventListener('pointerdown', () => controls.autoRotate = false);
    (function loop() { controls.update(); renderer.render(scene, camera); requestAnimationFrame(loop); })();
  }, undefined, () => { box.innerHTML = '<span class="stl-loading">Could not load the model.</span>'; });
}
document.querySelectorAll('.stl-card').forEach(c => {
  c.querySelector('button').addEventListener('click', () => view(c));
  c.querySelector('img').addEventListener('click', () => view(c));
});
</script>
```
