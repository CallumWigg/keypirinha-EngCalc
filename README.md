# EngCalc for Keypirinha

**EngCalc** is a powerful engineering calculator plugin for Keypirinha. It combines an expression evaluator with a dimensional analysis engine, allowing you to perform calculations using physical units mixed with raw numbers.

It automatically detects the resulting unit type (Pressure, Force, Torque, etc.) and formats the output into common engineering units.

## Features

* **Smart Units:** Type `100kN / 50mm2` and get `2 GPa` (Pressure).
* **Machine Design:** Calculate Torque (`100hp / 2000rpm`), Spring Rates, and Inertia.
* **Materials Library:** Built-in AS/NZS steel grades (`G350`), Stainless, Aluminium, and Titanium properties.
* **Geometric Shortcuts:** Helpers for Area Moments of Inertia (`I_rect`), Circle Areas (`circle`), and Cylinder Volumes.
* **Unit Conversion:** Supports Imperial/Metric mixing (`5in + 20mm`).
* **Configurable:** Define your own materials in `engcalc.ini`.

## Usage

Activate Keypirinha and type `eng` to start.

### Basics
| Input | Result | Note |
| :--- | :--- | :--- |
| `100N / 2mm2` | **50 MPa** | Stress Calculation |
| `5in + 20mm` | **147 mm** | Unit Mixing |
| `2000mAh * 3.7V` | **7.4 Wh** | Battery Energy |

### Machine Design
| Input | Result | Note |
| :--- | :--- | :--- |
| `torque(100hp, 2000rpm)` | **356 Nm** | Torque from Power/RPM |
| `I_rect(10mm, 50mm)` | **104166 mm⁴** | Area Moment of Inertia |
| `100N / 5mm` | **20 N/mm** | Spring Rate |

### Materials
Use the `mat` object to access density (`rho`), Young's Modulus (`E`), and Yield Strength (`Sy`).

* `mat.G350.Sy` -> **350 MPa**
* `mat.SS316.rho` -> **8000 kg/m³**
* `mat.Al.A6061.E` -> **69 GPa**

**Example:** Calculate mass of a steel bar:
`cyl(20mm, 1m) * mat.steel.mild.rho` -> **2.46 kg**

## Configuration

You can add your own materials by editing `engcalc.ini` in your `Keypirinha/User` folder:

```ini
[material/MySpecialAlloy]
E = 210GPa
rho = 7800kg/m3
Sy = 900MPa

```

Now you can use `mat.user.MySpecialAlloy.Sy` in your calculations.

## License

MIT License.

```

```