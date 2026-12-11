# Kotlin and Compose

- **`catch (e: Exception)` around a suspend call.** It also catches cancellation, so a cancelled job keeps going. Rethrow `CancellationException`, or catch narrower types.
- **`GlobalScope` or a scope nobody cancels.** Work outlives the screen; use `viewModelScope`, `lifecycleScope` or a scope you cancel.
- **Blocking calls on the main thread:** disk, network, a database query outside `Dispatchers.IO`.
- **`!!` on data from outside** the app.
- **`runCatching` that swallows the failure** and returns a default (see `any.md`).
- **State held in a plain variable in a composable,** so it resets on every recomposition; use `remember`, or `rememberSaveable` for what must survive rotation and process death.
- **A side effect in the body of a composable** instead of `LaunchedEffect` or `DisposableEffect`.
- **Collecting a flow without the lifecycle** (`collectAsStateWithLifecycle` or `repeatOnLifecycle`), so it runs in the background.
- **A `LazyColumn` without stable keys,** so items jump or lose state when the list changes.
- **A permission asked at launch** rather than at the moment it is needed, and no path for "denied".
