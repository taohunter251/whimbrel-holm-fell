# Three.js Generation — Rules Reference

Compact reference for code-generation LLMs. Every rule here is enforced by static analysis, sandbox execution, or post-execution validation. Code that violates any rule is rejected.

## Function signature

Declare the default export as a synchronous function called `generate` with the single parameter `THREE`.

- The module must have exactly **one** export: the default function.
- The function must be **synchronous** (no `async`, no returning a Promise).
- `THREE` is the **only** API available — passed as the function parameter, not a global.
- Top-level code **cannot** reference `THREE`. Helper functions must receive it as a parameter.
- No `import` or `require` statements. No external dependencies.
- Return a `Group`, `Mesh`, `LineSegments`, or `Points`. Returning `null`/`undefined`/other types fails.

## Limits

| Resource | Limit |
|----------|-------|
| Vertices (sum of `geometry.attributes.position.count`) | 250,000 |
| Draw calls (nodes where `isMesh`/`isLine`/`isPoints`) | 200 |
| Scene-graph depth | 32 |
| InstancedMesh instances (sum of `.count`) | 50,000 |
| Texture data (all `DataTexture` buffers via materials) | 4,194,304 bytes (4 MB) |
| Bounding box (all axes) | [-0.5, 0.5] |
| Execution time (module eval + `generate()` call) | 5,000 ms |
| JS heap | 256 MB |
| File size | 1 MB |
| Total literal bytes (strings + numbers + template quasis) | 50 KB |

The 50 KB literal budget prevents embedding precomputed vertex data. All geometry must be constructed algorithmically.

## Coordinate system

- Y-up orientation.
- **+Z is the forward axis.** The camera looks down -Z, so models should face +Z.
- Origin at the geometric center of the asset.
- The wrapper centers and uniformly normalizes the asset into [-0.5, 0.5].

## Determinism

Code must be fully deterministic — two executions produce identical geometry.

Forbidden:
- `Math.random()` — use algorithmic variation derived from position, index, or constants.
- `Date`, `Date.now()`, `new Date()` — all `Date` references rejected at parse time.
- `performance.now()`, `performance` global.
- `THREE.MathUtils.seededRandom`, `THREE.MathUtils.generateUUID`.
- `crypto`, `crypto.getRandomValues`.

## Allowed Three.js APIs

Everything accessed via `THREE.X` is checked against this allowlist. Anything not listed is rejected.

**Geometry:** `BufferGeometry`, `BufferAttribute`, `InterleavedBuffer`, `InterleavedBufferAttribute`, `Float32BufferAttribute`, `Uint8BufferAttribute`, `Uint16BufferAttribute`, `Uint32BufferAttribute`, `Int8BufferAttribute`, `Int16BufferAttribute`, `Int32BufferAttribute`, `BoxGeometry`, `SphereGeometry`, `CylinderGeometry`, `CapsuleGeometry`, `ConeGeometry`, `TorusGeometry`, `TorusKnotGeometry`, `PlaneGeometry`, `CircleGeometry`, `RingGeometry`, `TetrahedronGeometry`, `OctahedronGeometry`, `DodecahedronGeometry`, `IcosahedronGeometry`, `PolyhedronGeometry`, `ExtrudeGeometry`, `LatheGeometry`, `ShapeGeometry`, `TubeGeometry`, `EdgesGeometry`, `WireframeGeometry`.

**Materials:** `MeshStandardMaterial`, `MeshPhysicalMaterial`, `MeshBasicMaterial`, `PointsMaterial`, `LineBasicMaterial`, `LineDashedMaterial`.

Material / object pairing is **not enforced by the validator** but it matters for what renders. Use mesh materials (`MeshStandardMaterial` / `MeshPhysicalMaterial` / `MeshBasicMaterial`) on `Mesh` and `InstancedMesh`. Use `PointsMaterial` on `Points`. Use `LineBasicMaterial` or `LineDashedMaterial` on `Line` and `LineSegments`. Mis-pairings pass validation but render incorrectly, costing VLM judging points.

**Textures:** `DataTexture` only. Data must be generated procedurally in code.

**Math:** `Vector2`, `Vector3`, `Vector4`, `Matrix3`, `Matrix4`, `Quaternion`, `Euler`, `Box2`, `Box3`, `Sphere`, `Plane`, `Ray`, `Line3`, `Triangle`, `Spherical`, `Cylindrical`, `Color`, `MathUtils` (excluding `seededRandom` and `generateUUID`).

**Curves & shapes:** `Curve`, `CurvePath`, `Shape`, `Path`, `CatmullRomCurve3`, `CubicBezierCurve3`, `LineCurve3`, `QuadraticBezierCurve3`, `EllipseCurve`, `ArcCurve`, `LineCurve`, `SplineCurve`, `QuadraticBezierCurve`, `CubicBezierCurve`.

**Objects:** `Object3D`, `Group`, `Mesh`, `InstancedMesh`, `Line`, `LineSegments`, `Points`.

**Constants:** `SRGBColorSpace`, `LinearSRGBColorSpace`, `NoColorSpace`, `FrontSide`, `BackSide`, `DoubleSide`, `NormalBlending`, `AdditiveBlending`, `SubtractiveBlending`, `MultiplyBlending`, `NoBlending`, `NearestFilter`, `LinearFilter`, `NearestMipmapNearestFilter`, `LinearMipmapNearestFilter`, `NearestMipmapLinearFilter`, `LinearMipmapLinearFilter`, `RepeatWrapping`, `ClampToEdgeWrapping`, `MirroredRepeatWrapping`, `RGBAFormat`, `RGBFormat`, `RGFormat`, `RedFormat`, `LuminanceFormat`, `UnsignedByteType`, `HalfFloatType`, `FloatType`, `StaticDrawUsage`, `DynamicDrawUsage`, `StreamDrawUsage`.

## Prohibited APIs

These identifiers are rejected anywhere in the code (even as local variable names):

`eval`, `Function`, `setTimeout`, `setInterval`, `setImmediate`, `queueMicrotask`, `fetch`, `XMLHttpRequest`, `WebSocket`, `document`, `window`, `navigator`, `localStorage`, `sessionStorage`, `indexedDB`, `OffscreenCanvas`, `HTMLCanvasElement`, `crypto`, `Date`, `performance`, `Proxy`, `Reflect`, `WeakRef`, `FinalizationRegistry`, `SharedArrayBuffer`, `Atomics`, `Worker`, `process`, `module`, `global`, `globalThis`, `self`, `require`, `import`.

Prohibited Three.js APIs: any loader (`GLTFLoader`, `TextureLoader`, etc.), `ShaderMaterial`, `RawShaderMaterial`, `MeshLambertMaterial`, `MeshPhongMaterial`, `CanvasTexture`, `VideoTexture`, `CompressedTexture`, `CubeTexture`, `AnimationMixer`, `AnimationClip`, `KeyframeTrack`, `Skeleton`, `SkinnedMesh`, `Bone`, morph targets.

Access THREE members directly by name. Computed access is forbidden.

## Allowed globals (top-level code only)

`Math`, `Number`, `String`, `Array`, `Object`, `Symbol`, `JSON`, `Map`, `Set`, `Boolean`, `Error`, `TypeError`, `RangeError`, `Infinity`, `NaN`, `undefined`, `parseInt`, `parseFloat`, `isFinite`, `isNaN`, `BigInt`, `ArrayBuffer`, `DataView`, `Int8Array`, `Uint8Array`, `Uint8ClampedArray`, `Int16Array`, `Uint16Array`, `Int32Array`, `Uint32Array`, `Float32Array`, `Float64Array`, `BigInt64Array`, `BigUint64Array`.

Plus any identifiers declared locally (`const`, `let`, `var`, function parameters).

## Essential patterns

- Model at natural scale. The wrapper performs the final uniform fit.
- Use procedurally generated pixel data for textures. Set the texture update flag and supply UVs for mapped geometry.
- Reuse geometry and materials. Use `InstancedMesh` for repeated elements.

## Failure codes

When validation fails, the error has the shape `{ stage, rule, detail }`. Common codes:

| Rule Code | Cause |
|-----------|-------|
| `MISSING_DEFAULT_EXPORT` | No `export default function` |
| `ASYNC_NOT_ALLOWED` | `async` function or Promise return |
| `FORBIDDEN_IDENTIFIER` | Used `fetch`, `Date`, `window`, etc. |
| `IDENTIFIER_NOT_ALLOWED` | Used an identifier not on the globals allowlist |
| `FORBIDDEN_THREE_API` | Used a real Three.js API that is deliberately disallowed |
| `UNKNOWN_THREE_API` | Referenced `THREE.X` where X is not a real Three.js member (typo or hallucination) |
| `THREE_ALIAS_FORBIDDEN` | Use THREE directly. Never alias the namespace or pass it under another name. |
| `THREE_AT_TOP_LEVEL` | Referenced `THREE` outside `generate()` body |
| `COMPUTED_PROPERTY_ACCESS` | Computed THREE property access is prohibited. |
| `LITERAL_BUDGET_EXCEEDED` | Total literal bytes > 50 KB |
| `EXECUTION_THREW` | `generate()` threw an exception |
| `INVALID_RETURN_TYPE` | Returned wrong type or null |
| `TIMEOUT_EXCEEDED` | Exceeded 5 s wall-clock |
| `VERTEX_LIMIT_EXCEEDED` | More than 250,000 vertices |
| `DRAW_CALL_LIMIT_EXCEEDED` | More than 200 draw calls |
| `DEPTH_LIMIT_EXCEEDED` | Scene graph deeper than 32 |
| `INSTANCE_LIMIT_EXCEEDED` | More than 50,000 instances |
| `TEXTURE_DATA_EXCEEDED` | More than 4 MB texture data |
| `BOUNDING_BOX_OUT_OF_RANGE` | Asset outside [-0.5, 0.5] |
| `EMPTY_SCENE` | Bounding box is empty |
