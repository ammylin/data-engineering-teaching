# Data engineering teaching materials

Demos and classroom activities for my work as a graduate teaching assistant for IDS 706: Data Engineering Systems at Duke University. Start with Python workflows, then explore containerization, data quality, and the pieces of a small ML pipeline.

| Module | What students practice | Material |
| --- | --- | --- |
| [Python workflows](python-workflows/) | Environments, tests, Makefiles, Docker, and GitHub Actions | Standalone student project and browser lab |
| [Containerization](containerization/) | Package a weather analysis with Docker, Compose, and Dev Containers | Code and notebook in this repository |
| [Data quality](data-quality/) | Investigate synthetic deliveries with SQL, Python, and reconciliation controls | Classroom notebook and supplied inputs in this repository |
| [Pipeline demo](pipeline-demo/) | Follow simulated orders through preprocessing, training, inference, and a dashboard | Linked DashBite teaching fork |

## Use a module

The two modules stored here each have their own setup instructions and dependencies. Open the module folder and run commands there. This repository does not require one shared Python environment for every activity.

The introductory Python project stays in its [standalone repository](https://github.com/ammylin/IDS706-demo-wk-1), where students can clone or fork the complete project and see its Actions workflow at the repository root. Its [live browser lab](https://ammylin.github.io/IDS706-demo-wk-1/) remains at the same address. DashBite stays in its [original fork](https://github.com/ammylin/TestingAndContainerizationDemo) to preserve its upstream relationship.

## Attribution and maintenance

The containerization and data-quality repositories were imported with their complete Git histories. [sources.json](sources.json) records the imported commits, and [CREDITS.md](CREDITS.md) describes authorship and licensing. The data-quality module retains its learner-assistance guidance and original exercise inputs.

[Ammy Lin](https://github.com/ammylin) · [Project writeups](https://ammylin.com/projects/) · [ML investigations](https://github.com/ammylin/aipi590-ml-investigations)
