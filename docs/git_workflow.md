# Git workflow – Smart EV Route Planner

## Branch map

```text
main
└── develop
    ├── feature/environment-integration   # Lý Gia Bảo
    ├── feature/search-algorithms         # Thành Khang
    ├── feature/agent-logic               # Hùng Mạnh
    ├── feature/dashboard-testing        # Thành Đạt
    ├── feature/ml-energy-planning        # Việt Đức
    └── feature/data-pipeline             # Nhi
```

## Branch policy

- `main`: stable/demo-ready branch. No direct pushes.
- `develop`: integration branch. No direct pushes.
- Every member pushes only to their assigned feature branch.
- Every feature PR targets `develop`.
- Only the team lead creates a PR from `develop` to `main` after tests pass.
- Protect `main` and `develop` in GitHub Settings → Rules → Rulesets (or Branch protection rules): require PR, require at least one approval if available, require status checks after CI is configured, require conversation resolution, block force pushes and deletion.

## First-time setup

```bash
git clone https://github.com/vovietduc/baitaplon_AI-.git
cd baitaplon_AI-
git fetch origin
git switch develop
git pull origin develop
git switch feature/<your-branch>
git merge develop
```

## Daily work

```bash
git status
git add <specific-files>
git commit -m "feat(<scope>): <short-description>"
git push -u origin feature/<your-branch>
```

Then open a Pull Request on GitHub:
- Base: `develop`
- Compare: your feature branch
- Include task ID(s), summary, test command/output, screenshots for UI, and API/schema changes.
- Request review from a teammate before merge.

## Keep your branch current

```bash
git fetch origin
git switch feature/<your-branch>
git merge origin/develop
# resolve conflicts, run tests, then:
git push origin feature/<your-branch>
```

Do not force-push shared branches. Do not run `git push origin main` or `git push origin develop`.

## Suggested PR checklist

- [ ] PR targets `develop`.
- [ ] Only files in the task's ownership area are changed, or cross-module changes were agreed in advance.
- [ ] Tests added/updated and passing.
- [ ] Public APIs and data schema are documented.
- [ ] No secrets, virtual environments, private datasets or oversized model files.
- [ ] Reviewer has checked the diff.
