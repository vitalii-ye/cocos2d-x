try:
	from .gen_libs import LibsCompiler
	from .gen_simulator import SimulatorCompiler
	from .gen_templates import TemplateGenerator
except ImportError:
	from gen_libs import LibsCompiler
	from gen_simulator import SimulatorCompiler
	from gen_templates import TemplateGenerator
