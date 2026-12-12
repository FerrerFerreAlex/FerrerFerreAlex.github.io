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
