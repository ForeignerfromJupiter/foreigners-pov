# Swift and SwiftUI

- **`assert` guarding something that matters.** It is removed in release builds; use `precondition` or handle the case.
- **State assumed across an `await`.** Anything read before the suspension point can have changed after it; read it again or hold it in a local.
- **A bare `Task { }` with no owner.** It keeps running after the screen is gone and is never cancelled; tie it to the view's `.task` or keep and cancel the handle.
- **UI updated off the main actor.** Mark the type or function `@MainActor`, or hop to it.
- **`try?` that hides a failure** the person should see (see `any.md`).
- **Force unwraps (`!`) on data from outside:** the network, storage, a URL, the user.
- **Retain cycles in closures** stored on the object they capture (`[weak self]` where the closure outlives the call).
- **`@State` used for data owned elsewhere,** so the view shows a stale copy.
- **Work in `body` or an initializer** that runs on every redraw (formatting, sorting, decoding).
- **A permission asked at launch** rather than at the moment it is needed, and no path for "denied".
