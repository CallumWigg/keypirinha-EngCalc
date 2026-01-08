import keypirinha as kp
import keypirinha_util as kpu
import re
import math
import operator

# --- 1. UNIT ENGINE & REGISTRY ---

class UnitRegistry:
    def __init__(self):
        self.units = {}
        self.prefixes = {
            'p': 1e-12, 'n': 1e-9, 'u': 1e-6, 'm': 1e-3, 'c': 1e-2, 'd': 0.1,
            'k': 1e3, 'M': 1e6, 'G': 1e9, 'T': 1e12
        }
        self.dim_names = {}

        # --- DEFINITIONS ---
        # Note: We define 'inch' instead of 'in' to avoid Python keyword collision
        self.define('m', 1.0, (0,1,0,0,0,0,0))
        self.define('kg', 1.0, (1,0,0,0,0,0,0))
        self.define('s', 1.0, (0,0,1,0,0,0,0))
        self.define('A', 1.0, (0,0,0,1,0,0,0))
        self.define('K', 1.0, (0,0,0,0,1,0,0))
        self.define('mol', 1.0, (0,0,0,0,0,1,0))
        self.define('cd', 1.0, (0,0,0,0,0,0,1))
        self.define('rad', 1.0, (0,0,0,0,0,0,0)) 
        self.define('deg', math.pi/180.0, (0,0,0,0,0,0,0)) 

        # Time
        self.define('min', 60.0, (0,0,1,0,0,0,0))
        self.define('h', 3600.0, (0,0,1,0,0,0,0))
        self.define('day', 86400.0, (0,0,1,0,0,0,0))
        self.define('yr', 31557600.0, (0,0,1,0,0,0,0)) 

        # Geometry 
        self.define('mm', 0.001, (0,1,0,0,0,0,0))
        self.define('cm', 0.01, (0,1,0,0,0,0,0))
        self.define('km', 1000.0, (0,1,0,0,0,0,0))
        self.define('inch', 0.0254, (0,1,0,0,0,0,0)) # Renamed from 'in'
        self.define('ft', 0.3048, (0,1,0,0,0,0,0))
        self.define('yd', 0.9144, (0,1,0,0,0,0,0))
        self.define('mi', 1609.34, (0,1,0,0,0,0,0))
        self.define('nm', 1852.0, (0,1,0,0,0,0,0))    
        self.define('thou', 2.54e-5, (0,1,0,0,0,0,0))
        self.define('micron', 1e-6, (0,1,0,0,0,0,0))
        
        # Area Moments
        self.define('m4', 1.0, (0,4,0,0,0,0,0))
        self.define('mm4', 1e-12, (0,4,0,0,0,0,0)) 
        self.define('cm4', 1e-8, (0,4,0,0,0,0,0))
        self.define('in4', 4.1623e-7, (0,4,0,0,0,0,0))

        # Fluids 
        self.define('L', 0.001, (0,3,0,0,0,0,0))
        self.define('mL', 1e-6, (0,3,0,0,0,0,0))
        self.define('gal', 0.00378541, (0,3,0,0,0,0,0))
        self.define('floz', 2.95735e-5, (0,3,0,0,0,0,0))
        self.define('GPM', 6.309e-5, (0,3,-1,0,0,0,0))
        self.define('CFM', 0.0004719, (0,3,-1,0,0,0,0))

        # Mechanics
        self.define('g', 0.001, (1,0,0,0,0,0,0))
        self.define('t', 1000.0, (1,0,0,0,0,0,0))     
        self.define('lb', 0.453592, (1,0,0,0,0,0,0))
        self.define('oz', 0.0283495, (1,0,0,0,0,0,0))
        self.define('slug', 14.5939, (1,0,0,0,0,0,0))
        self.define('N', 1.0, (1,1,-2,0,0,0,0))
        self.define('kN', 1000.0, (1,1,-2,0,0,0,0))
        self.define('lbf', 4.44822, (1,1,-2,0,0,0,0))
        self.define('kip', 4448.22, (1,1,-2,0,0,0,0))

        # Torque
        self.define('Nm', 1.0, (1,2,-2,0,0,0,0))
        self.define('lbft', 1.35582, (1,2,-2,0,0,0,0))
        self.define('ozin', 0.00706155, (1,2,-2,0,0,0,0))
        self.define('kgm2', 1.0, (1,2,0,0,0,0,0))

        # Pressure
        self.define('Pa', 1.0, (1,-1,-2,0,0,0,0))
        self.define('MPa', 1e6, (1,-1,-2,0,0,0,0))
        self.define('GPa', 1e9, (1,-1,-2,0,0,0,0))
        self.define('bar', 1e5, (1,-1,-2,0,0,0,0))
        self.define('psi', 6894.76, (1,-1,-2,0,0,0,0))
        self.define('ksi', 6.89476e6, (1,-1,-2,0,0,0,0))
        self.define('atm', 101325, (1,-1,-2,0,0,0,0))
        self.define('Torr', 133.322, (1,-1,-2,0,0,0,0))
        self.define('mmHg', 133.322, (1,-1,-2,0,0,0,0))
        self.define('inHg', 3386.39, (1,-1,-2,0,0,0,0))
        self.define('inH2O', 249.088, (1,-1,-2,0,0,0,0))

        # Energy/Power
        self.define('J', 1.0, (1,2,-2,0,0,0,0))
        self.define('kJ', 1000.0, (1,2,-2,0,0,0,0))
        self.define('W', 1.0, (1,2,-3,0,0,0,0))
        self.define('kW', 1000.0, (1,2,-3,0,0,0,0))
        self.define('cal', 4.184, (1,2,-2,0,0,0,0))
        self.define('BTU', 1055.06, (1,2,-2,0,0,0,0))
        self.define('kWh', 3.6e6, (1,2,-2,0,0,0,0))
        self.define('Wh', 3600.0, (1,2,-2,0,0,0,0))
        self.define('hp', 745.7, (1,2,-3,0,0,0,0))
        self.define('ton', 3516.85, (1,2,-3,0,0,0,0))

        # Electrical/Other
        self.define('mph', 0.44704, (0,1,-1,0,0,0,0))
        self.define('kph', 0.277778, (0,1,-1,0,0,0,0))
        self.define('kn', 0.514444, (0,1,-1,0,0,0,0))
        self.define('Hz', 1.0, (0,0,-1,0,0,0,0))
        self.define('rpm', 0.10472, (0,0,-1,0,0,0,0))
        self.define('V', 1.0, (1,2,-3,-1,0,0,0))
        self.define('mV', 0.001, (1,2,-3,-1,0,0,0))
        self.define('kV', 1000.0, (1,2,-3,-1,0,0,0))
        self.define('ohm', 1.0, (1,2,-3,-2,0,0,0))
        self.define('F', 1.0, (-1,-2,4,2,0,0,0))
        self.define('H', 1.0, (1,2,-2,-2,0,0,0))
        self.define('C', 1.0, (0,0,1,1,0,0,0))
        self.define('mAh', 3.6, (0,0,1,1,0,0,0))
        self.define('Ah', 3600.0, (0,0,1,1,0,0,0))
        self.define('degC', 1.0, (0,0,0,0,1,0,0))
        self.define('degF', 5/9, (0,0,0,0,1,0,0))

        # DIMENSION NAMES
        self.register_dim_name((0,0,0,0,0,0,0), "Dimensionless / Ratio")
        self.register_dim_name((1,1,-2,0,0,0,0), "Force")
        self.register_dim_name((1,-1,-2,0,0,0,0), "Pressure / Stress / Modulus")
        self.register_dim_name((1,2,-2,0,0,0,0), "Energy / Torque")
        self.register_dim_name((1,2,-3,0,0,0,0), "Power")
        self.register_dim_name((0,1,0,0,0,0,0), "Length")
        self.register_dim_name((0,2,0,0,0,0,0), "Area")
        self.register_dim_name((0,3,0,0,0,0,0), "Volume")
        self.register_dim_name((0,4,0,0,0,0,0), "Area Moment of Inertia (I)")
        self.register_dim_name((0,1,-1,0,0,0,0), "Velocity")
        self.register_dim_name((0,1,-2,0,0,0,0), "Acceleration")
        self.register_dim_name((1,0,0,0,0,0,0), "Mass")
        self.register_dim_name((1,-3,0,0,0,0,0), "Density")
        self.register_dim_name((1,-2,0,0,0,0,0), "Spring Rate (Force/Length)")
        self.register_dim_name((1,2,0,0,0,0,0), "Mass Moment of Inertia")
        self.register_dim_name((1,2,-3,-1,0,0,0), "Voltage")
        self.register_dim_name((0,0,1,1,0,0,0), "Electric Charge")

    def define(self, name, factor, dims):
        self.units[name] = {'factor': factor, 'dims': dims}
    
    def register_dim_name(self, dims, name):
        self.dim_names[dims] = name

    def resolve(self, name):
        # Handle manual alias for 'in' -> 'inch'
        if name == 'in': name = 'inch'
        
        if name in self.units: return 1.0, self.units[name]
        if len(name) > 1 and name[0] in self.prefixes:
            base = name[1:]
            if base == 'in': base = 'inch' # Handle min, cin, etc? Unlikely, but safety.
            if base in self.units: return self.prefixes[name[0]], self.units[base]
        return None, None

    def get_dim_name(self, dims):
        return self.dim_names.get(dims, "Custom Unit")

    def get_compatible_units(self, target_dims):
        matches = []
        for name, data in self.units.items():
            if data['dims'] == target_dims: matches.append(name)
            if name in ['m', 'Pa', 'N', 'W', 'J', 'g', 'V', 'A', 'Hz', 's', 'L', 'ohm', 'bar', 'F', 'H', 'm4', 'inch']:
                for p in ['m', 'k', 'M', 'G', 'u', 'n', 'p']: matches.append(p + name)
        return matches

REGISTRY = UnitRegistry()

# --- 2. MATERIALS LIBRARY ---

class MatProp:
    def __init__(self, name, E_Pa, rho, Sy_Pa):
        self.name = name
        self.E = Quantity(E_Pa, (1,-1,-2,0,0,0,0))   
        self.rho = Quantity(rho, (1,-3,0,0,0,0,0))   
        self.Sy = Quantity(Sy_Pa, (1,-1,-2,0,0,0,0)) 

class MatGroup:
    pass

class MaterialsLib:
    def __init__(self):
        self.steel = MatGroup()
        self.steel.mild = MatProp("Mild Steel", 200e9, 7850, 250e6)
        self.steel.G250 = MatProp("AS G250", 200e9, 7850, 250e6)
        self.steel.G300 = MatProp("AS G300", 200e9, 7850, 300e6)
        self.steel.G350 = MatProp("AS G350", 200e9, 7850, 350e6)
        self.steel.G400 = MatProp("AS G400", 200e9, 7850, 400e6)
        
        self.SS = MatGroup()
        self.SS.S304 = MatProp("304 SS", 193e9, 8000, 215e6)
        self.SS.S316 = MatProp("316 SS", 193e9, 8000, 205e6)

        self.Al = MatGroup()
        self.Al.A6061 = MatProp("6061-T6", 69e9, 2700, 276e6)
        self.Al.A5052 = MatProp("5052-H32", 70e9, 2680, 193e6)
        self.Al.A7075 = MatProp("7075-T6", 71e9, 2810, 503e6)

        self.misc = MatGroup()
        self.misc.Ti = MatProp("Ti-6Al-4V", 113e9, 4430, 880e6)
        
        self.user = MatGroup()
        self.G350 = self.steel.G350
        self.S304 = self.SS.S304
        self.A6061 = self.Al.A6061

    def add_custom(self, name, E, rho, Sy):
        prop = MatProp(name, E, rho, Sy)
        setattr(self.user, name, prop)
        if not hasattr(self, name):
            setattr(self, name, prop)

MAT_LIB = MaterialsLib()

# --- 3. QUANTITY CLASS ---

class Quantity:
    def __init__(self, value, dims=(0,0,0,0,0,0,0)):
        self.value = float(value)
        self.dims = dims 

    def __repr__(self): return f"{self.value:g} {self.dims}"

    def format(self, target_unit=None):
        if target_unit:
            prefix, data = REGISTRY.resolve(target_unit)
            if data and data['dims'] == self.dims:
                val = self.value / (data['factor'] * prefix)
                return f"{val:g} {target_unit}"
        return f"{self.value:g}"

    def format_base(self):
        # SI Base: kg, m, s, A, K, mol, cd
        base_units = ["kg", "m", "s", "A", "K", "mol", "cd"]
        numer = []
        denom = []
        for i, p in enumerate(self.dims):
            if p == 0: continue
            u = base_units[i]
            if p > 0:
                if p == 1: numer.append(u)
                else: numer.append(f"{u}^{p:g}")
            else:
                p_abs = -p
                if p_abs == 1: denom.append(u)
                else: denom.append(f"{u}^{p_abs:g}")
        
        res_str = ""
        if numer: res_str = " ".join(numer)
        else: res_str = "1"
        if denom: res_str += " / " + " ".join(denom)
        return f"{self.value:g} {res_str}"

    def _op(self, other, op):
        if isinstance(other, (int, float)):
            return Quantity(op(self.value, other), self.dims)
        if isinstance(other, Quantity):
            new_dims = list(self.dims)
            if op in [operator.add, operator.sub]:
                if self.dims != other.dims: raise ValueError(f"Unit Mismatch: {self.dims} vs {other.dims}")
                return Quantity(op(self.value, other.value), tuple(new_dims))
            elif op == operator.mul:
                new_dims = tuple(a+b for a,b in zip(self.dims, other.dims))
            elif op == operator.truediv:
                new_dims = tuple(a-b for a,b in zip(self.dims, other.dims))
            return Quantity(op(self.value, other.value), new_dims)
        return NotImplemented

    # Left-side
    def __add__(self, o): return self._op(o, operator.add)
    def __sub__(self, o): return self._op(o, operator.sub)
    def __mul__(self, o): return self._op(o, operator.mul)
    def __truediv__(self, o): return self._op(o, operator.truediv)
    
    # Right-side (Fixes "100 * N" crash)
    def __radd__(self, o): return self._op(o, operator.add)
    def __rsub__(self, o): return Quantity(o - self.value, self.dims) 
    def __rmul__(self, o): return self._op(o, operator.mul)
    def __rtruediv__(self, o): 
        inv_dims = tuple(-d for d in self.dims)
        return Quantity(o / self.value, inv_dims)

    def __pow__(self, p):
        return Quantity(self.value**p, tuple(d*p for d in self.dims))
    def __neg__(self): return Quantity(-self.value, self.dims)

# --- 4. KEYPIRINHA PLUGIN ---

class EngCalc(kp.Plugin):
    ITEM_CAT = kp.ItemCategory.USER_BASE + 1
    
    def __init__(self):
        super().__init__()
        
    def on_catalog(self):
        self.set_catalog([
            self.create_item(
                category=kp.ItemCategory.KEYWORD,
                label="EngCalc",
                short_desc="Eng: 100N/50mm2 | 5in | mat.G350.Sy",
                target="eng",
                args_hint=kp.ItemArgsHint.REQUIRED,
                hit_hint=kp.ItemHitHint.NOARGS
            )
        ])
    
    def on_start(self):
        self._read_config()

    def on_events(self, flags):
        if flags & kp.Events.PACKCONFIG:
            self._read_config()

    def _read_config(self):
        settings = self.load_settings()
        for section in settings.sections():
            if section.lower().startswith("material/"):
                mat_name = section.split("/", 1)[1].strip()
                try:
                    def parse_val(key):
                        raw = settings.get_stripped(key, section=section, fallback="0")
                        res = self.parse_and_eval(raw)
                        return res.value if isinstance(res, Quantity) else float(raw)
                    MAT_LIB.add_custom(mat_name, parse_val("E"), parse_val("rho"), parse_val("Sy"))
                except Exception as e:
                    self.err(f"Failed to load material {mat_name}: {e}")

    def get_context(self):
        ctx = {
            "math": math, "sqrt": math.sqrt, "pi": math.pi, "e": math.e,
            "sin": math.sin, "cos": math.cos, "tan": math.tan,
            "asin": math.asin, "acos": math.acos, "atan": math.atan,
            "log": math.log10, "ln": math.log, "exp": math.exp,
            "mat": MAT_LIB
        }
        ctx['g0'] = Quantity(9.80665, (0,1,-2,0,0,0,0))
        ctx['R_gas'] = Quantity(8.314, (1,2,-2,0,-1,-1,0))
        ctx['c'] = Quantity(299792458, (0,1,-1,0,0,0,0))
        
        ctx['I_rect'] = lambda b, h: (b * (h**3)) / 12.0
        ctx['I_circ'] = lambda d: (Quantity(math.pi, (0,0,0,0,0,0,0)) * (d**4)) / 64.0
        ctx['J_circ'] = lambda d: (Quantity(math.pi, (0,0,0,0,0,0,0)) * (d**4)) / 32.0
        ctx['circle'] = lambda d: Quantity(math.pi/4, (0,0,0,0,0,0,0)) * (d**2)
        ctx['cyl'] = lambda d, h: ctx['circle'](d) * h
        ctx['stress'] = lambda F, A: F / A
        ctx['strain'] = lambda dL, L: dL / L
        ctx['FOS'] = lambda limit, load: limit / load
        ctx['torque'] = lambda P, rpm: P / (rpm * (2*math.pi/60))
        return ctx

    def parse_and_eval(self, expr):
        # 1. Shorthand: Unit Powers "mm2" -> "mm**2"
        expr = re.sub(r'([a-zA-Z])([+-]?\d+)(?![0-9\.a-zA-Z_])', r'\1**\2', expr)

        # 2. Implicit Mult: "50mm" -> "(50 * mm)"
        # Regex updated to support Scientific Notation (1.2e-5)
        # It looks for numbers that ARE NOT followed by 'e' or 'E' plus a digit (sci notation)
        # Actually easier: Capture the full number (including sci notation) then the unit.
        
        pattern = r'(?<![a-zA-Z_])(\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)\s*([a-zA-Z]+(?:\*\*[-+]?\d+)?)'
        
        def replace_implicit(match):
            num_str = match.group(1)
            unit_str = match.group(2)
            
            # Special Handling for 'in' (Inch)
            # If the user typed "5in", we captured unit="in". We MUST return "inch" to eval.
            base_unit = unit_str.split('*')[0] # remove **2
            
            if base_unit == "in":
                # Convert "in" to "inch" in the string to be eval'd
                unit_str = unit_str.replace("in", "inch", 1)
                return f"({num_str} * {unit_str})"
                
            prefix, data = REGISTRY.resolve(base_unit)
            if data: return f"({num_str} * {unit_str})"
            else: return f"{num_str} * {unit_str}"

        expr = re.sub(pattern, replace_implicit, expr)

        # 3. Shorthand: "5(" -> "5*("
        expr = re.sub(r'(\d)(\()', r'\1 * \2', expr)

        ctx = self.get_context()
        tokens = re.findall(r'[a-zA-Z]+', expr)
        for token in tokens:
            if token in ctx: continue 
            if token == 'mat': continue
            
            # Resolve 'in' -> 'inch' manually for token lookup
            lookup_token = 'inch' if token == 'in' else token
            
            prefix, data = REGISTRY.resolve(lookup_token)
            if data:
                # We inject 'inch' into context, but we also inject 'in' if possible (no we cant, keyword)
                # The regex above (step 2) replaced 'in' with 'inch' in the string.
                # So we just need to ensure 'inch' is in the context.
                ctx[lookup_token] = Quantity(data['factor'] * prefix, data['dims'])

        try:
            return eval(expr, ctx)
        except Exception:
            return None

    def on_suggest(self, user_input, items_chain):
        if not items_chain or items_chain[0].target() != "eng": return
        if not user_input: return

        res = self.parse_and_eval(user_input)
        suggestions = []

        if isinstance(res, Quantity):
            dim_name = REGISTRY.get_dim_name(res.dims)
            compatible = REGISTRY.get_compatible_units(res.dims)
            
            if res.dims == (0,0,0,0,0,0,0):
                suggestions.append(self.create_item(
                    category=self.ITEM_CAT,
                    label=f"= {res.value:g}",
                    short_desc="Dimensionless / Ratio",
                    target=f"{res.value:g}",
                    args_hint=kp.ItemArgsHint.FORBIDDEN,
                    hit_hint=kp.ItemHitHint.IGNORE
                ))
            else:
                def rank(u):
                    try:
                        v = float(res.format(u).split()[0])
                        score = abs(math.log10(abs(v) if v!=0 else 1e-12))
                        score += len(u)*0.1
                        return score
                    except: return 100
                
                compatible.sort(key=rank)
                
                if compatible:
                    best = compatible[0]
                    disp = res.format(best)
                    suggestions.append(self.create_item(
                        category=self.ITEM_CAT,
                        label=f"= {disp}",
                        short_desc=f"Result ({dim_name})",
                        target=disp,
                        args_hint=kp.ItemArgsHint.FORBIDDEN,
                        hit_hint=kp.ItemHitHint.IGNORE
                    ))
                
                # SI Base Fallback
                si_base = res.format_base()
                suggestions.append(self.create_item(
                    category=self.ITEM_CAT,
                    label=f"= {si_base}",
                    short_desc="Simplified SI Base Units",
                    target=si_base,
                    args_hint=kp.ItemArgsHint.FORBIDDEN,
                    hit_hint=kp.ItemHitHint.IGNORE
                ))

                suggestions.append(self.create_item(
                    category=self.ITEM_CAT,
                    label=f"Value: {res.value:g}",
                    short_desc=f"Copy raw value",
                    target=f"{res.value:g}",
                    args_hint=kp.ItemArgsHint.FORBIDDEN,
                    hit_hint=kp.ItemHitHint.IGNORE
                ))
                
                for u in compatible[1:6]:
                    disp = res.format(u)
                    suggestions.append(self.create_item(
                        category=self.ITEM_CAT,
                        label=f"= {disp}",
                        short_desc=f"in {u}",
                        target=disp,
                        args_hint=kp.ItemArgsHint.FORBIDDEN,
                        hit_hint=kp.ItemHitHint.IGNORE
                    ))

        elif isinstance(res, (int, float)):
             suggestions.append(self.create_item(
                category=self.ITEM_CAT,
                label=f"= {res:g}",
                short_desc="Scalar Result",
                target=str(res),
                args_hint=kp.ItemArgsHint.FORBIDDEN,
                hit_hint=kp.ItemHitHint.IGNORE
            ))

        self.set_suggestions(suggestions, kp.Match.ANY, kp.Sort.NONE)

    def on_execute(self, item, action):
        kpu.set_clipboard(item.target())