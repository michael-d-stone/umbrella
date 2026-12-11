# Contributing

Start with the [vision](VISION.md), [architecture](ARCHITECTURE.md), and [foundational decision](docs/decisions/0001-foundational-architecture.md). Preserve application independence, explicit sharing, headless use, and replaceable dependencies. Prefer small, understandable changes and standard-library solutions where practical. Do not introduce Docker, Kubernetes, microservice infrastructure, or unnecessary dependencies into the initial scaffold.

Complete a change with relevant verification and operating instructions the owner can follow independently. Update the app runbook for changes to installation, configuration, operation, upkeep, diagnosis, or recovery. Record what was exercised and on which environment. See [documentation and completion](UMBRELLA.md#documentation-and-completion).

Run the discovery checks with Python 3.11.2 (the tested baseline):

```sh
python3 -m unittest discover -s poc/tests -v
python3 poc/discover.py examples
```

No dependency installation is needed. See [deployment requirements](UI-AND-DEPLOYMENT.md#7-hosting-and-maintenance) for future deployment constraints.

Mark proposals and unresolved decisions clearly. Architecture changes should explain their motivation and consequences in a decision record. PostgreSQL–Git synchronization requires a specified and reviewed protocol before implementation. Never test against existing production databases, services, or application data.

See [independent modules](docs/specifications/modules.md) for the experimental declaration and third-party compatibility requirements.

## License policy

License selection is pending: all rights are reserved until a license is selected. Do not assume a public repository grants open-source reuse rights. Do not add a LICENSE file or source license identifiers before the owner selects a license. Before the first public release, GPLv3, AGPLv3, and Apache 2.0 will be evaluated against FOSS, independent third-party modules, and long-term software freedom goals. Contribution licensing terms must be resolved before accepting external code contributions.
