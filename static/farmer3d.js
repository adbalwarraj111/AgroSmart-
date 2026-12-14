/* 3D farmer for the login page (Three.js).
   Builds a small farmer from primitives and animates a walking cycle.
   Requires window.THREE (loaded in login.html). Fails silently if missing. */
(function () {
  var host = document.getElementById('farmer3d');
  if (!host || !window.THREE) return;

  var W = host.clientWidth || 110;
  var H = host.clientHeight || 150;

  var renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(W, H);
  host.appendChild(renderer.domElement);

  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(30, W / H, 0.1, 100);
  camera.position.set(0, 1.9, 9.2);
  camera.lookAt(0, 1.9, 0);

  scene.add(new THREE.AmbientLight(0xffffff, 0.75));
  var sun = new THREE.DirectionalLight(0xfff1c1, 0.9);
  sun.position.set(3, 5, 4);
  scene.add(sun);

  function mat(color) {
    return new THREE.MeshStandardMaterial({ color: color, roughness: 0.75, metalness: 0 });
  }
  var skin = mat(0xc68642), shirt = mat(0x2d6a8f), pants = mat(0x4a4a55),
      hat = mat(0xc0392b), boot = mat(0x3b2a1a), wood = mat(0x8b5e34),
      strap = mat(0x6b4f2a), hair = mat(0x1e1a17);

  function box(w, h, d, m) {
    return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  }

  var farmer = new THREE.Group();
  scene.add(farmer);

  // Torso (shirt) and belt
  var torso = box(0.9, 1.0, 0.55, shirt);
  torso.position.y = 2.0;
  farmer.add(torso);
  var belt = box(0.92, 0.12, 0.57, strap);
  belt.position.y = 1.55;
  farmer.add(belt);

  // Head, hair and hat
  var head = new THREE.Mesh(new THREE.SphereGeometry(0.42, 28, 20), skin);
  head.position.y = 2.9;
  farmer.add(head);
  var hairCap = new THREE.Mesh(new THREE.SphereGeometry(0.44, 24, 14, 0, Math.PI * 2, 0, Math.PI / 2.4), hair);
  hairCap.position.y = 2.98;
  farmer.add(hairCap);
  var brim = new THREE.Mesh(new THREE.CylinderGeometry(0.72, 0.72, 0.06, 32), hat);
  brim.position.y = 3.26;
  farmer.add(brim);
  var crown = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.46, 0.34, 28), hat);
  crown.position.y = 3.43;
  farmer.add(crown);

  // Legs: pivot at hip so they swing
  function makeLeg(x) {
    var pivot = new THREE.Group();
    pivot.position.set(x, 1.5, 0);
    var thigh = box(0.3, 1.45, 0.32, pants);
    thigh.position.y = -0.72;
    pivot.add(thigh);
    var foot = box(0.34, 0.16, 0.42, boot);
    foot.position.set(0, -1.5, 0.05);
    pivot.add(foot);
    farmer.add(pivot);
    return pivot;
  }
  var legL = makeLeg(-0.22);
  var legR = makeLeg(0.22);

  // Arms: pivot at shoulder
  function makeArm(x) {
    var pivot = new THREE.Group();
    pivot.position.set(x, 2.38, 0);
    var arm = box(0.26, 1.0, 0.26, shirt);
    arm.position.y = -0.5;
    pivot.add(arm);
    var hand = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 12), skin);
    hand.position.y = -1.05;
    pivot.add(hand);
    farmer.add(pivot);
    return pivot;
  }
  var armL = makeArm(-0.6);
  var armR = makeArm(0.6);

  // Hoe/stick held in right hand
  var stick = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.6, 12), wood);
  stick.position.set(0, -0.9, 0.1);
  stick.rotation.z = -0.25;
  armR.add(stick);
  var blade = box(0.45, 0.1, 0.12, mat(0x7a7a7a));
  blade.position.set(-0.2, -2.15, 0.1);
  blade.rotation.z = -0.25;
  armR.add(blade);

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var t = 0, last = performance.now();

  function pose(phase) {
    var s = Math.sin(phase);
    legL.rotation.x = s * 0.55;
    legR.rotation.x = -s * 0.55;
    armL.rotation.x = -s * 0.45;
    armR.rotation.x = -0.35 + s * 0.12; // right arm mostly holds the hoe
    farmer.position.y = Math.abs(Math.cos(phase)) * 0.06;
    farmer.rotation.z = s * 0.02;
  }

  function frame(now) {
    var dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!reduceMotion) {
      t += dt;
      pose(t * 6.5);
    }
    renderer.render(scene, camera);
    if (!reduceMotion) requestAnimationFrame(frame);
  }

  pose(0);
  requestAnimationFrame(frame);
})();
