# Contributing to Open Game Forge

Thanks for helping. Families, educators and developers are all welcome.

## How contributions are tracked

Contributions are tracked as **Hearth points**. Work is split into **units**: small pieces of work with a clear finish line and an agreed number of hours. Points are awarded only when a unit's check-in is reviewed and accepted. Reviewers earn points too.

## How to contribute

### 1. Find or propose a unit

- **Find one:** browse open issues with the `unit` label. Each one says what done looks like, the agreed hours and the reviewer.
- **Propose one:** open a new issue with the **Unit proposal** form. Say what done looks like and how many hours you think it will take. A maintainer agrees the hours with you and turns it into a unit.

### 2. Check out

Assign yourself to the unit issue. That is your check-out: it tells everyone you are working on it. A maintainer adds the `checked-out` label and an `estimate:N` label for the agreed hours. The estimate is fixed once the unit is checked out.

Please check out one unit at a time, and unassign yourself if you stop, so someone else can pick it up.

### 3. Do the work

1. Fork the repo and create a branch.
2. Make your change. Keep Godot projects in `games/godot/` and GDevelop projects in `games/gdevelop/`.
3. Use art and sound you made yourself, or CC0 or other openly licensed assets with the source and licence noted.

### 4. Check in

Open a pull request that links the unit with `Closes #N` (the pull request template has a spot for it). That is your check-in. Fill in the minors checklist in the template. A maintainer adds the `checked-in` label.

### 5. Review

The reviewer named on the unit reads the pull request and either:

- adds the `accepted` label (points are awarded for the unit's agreed hours), or
- adds the `rework` label and leaves comments. Rework is part of the same unit: it earns no extra points and costs none. Points are awarded when the reworked check-in is accepted.

### Labels

The labels are listed in [`.github/labels.yml`](../.github/labels.yml): `unit`, `proposed`, `checked-out`, `checked-in`, `accepted`, `rework`, and `estimate:1` to `estimate:8`.

## Protecting minors (required)

Many contributors here are kids. In commits, issues, pull requests, code comments, screenshots and assets:

- **No personal information about minors.** No full names, ages, birthdays, schools, locations, photos, voices or contact details.
- Use handles or first-name-free labels (for example `player-two` or `junior-dev`).
- Commit authors who are minors should use a handle and a GitHub `noreply` email address.
- Maintainers will remove anything that breaks this rule.

## Licensing

By contributing, you agree that code you contribute is licensed under MIT and docs and lesson content under CC-BY 4.0. See [`LICENSE`](../LICENSE) and [`CONTENT-LICENSE.md`](../CONTENT-LICENSE.md).
