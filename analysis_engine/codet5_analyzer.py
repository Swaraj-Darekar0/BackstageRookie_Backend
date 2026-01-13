import logging
from analysis_engine.orchestrator import AnalysisOrchestrator

logger = logging.getLogger(__name__)

class CodeT5Analyzer:
    """
    Main analyzer - uses AnalysisOrchestrator
    Supports both Basic and Full Access plans
    """
    
    def __init__(self, config=None):
        """Initialize with custom or default config"""
        if config is None:
            config = self._get_default_config()
        
        self.config = config
        self.orchestrator = AnalysisOrchestrator(self.config)
        
        # Log which features are enabled
        enabled_features = [name for name, cfg in config.items() 
                          if isinstance(cfg, dict) and cfg.get('enabled')]
        logger.info(f"CodeT5Analyzer initialized with features: {', '.join(enabled_features)}")
    
    def _get_default_config(self):
        """
        Default configuration - BASIC PLAN (Production Safe)
        Only external tools enabled
        """
        return {
            'regex': {'enabled': False, 'timeout': 30},
            'ast': {'enabled': False, 'timeout': 120},
            'external_tools': {'enabled': True, 'timeout': 180},
            'llm': {'enabled': False, 'timeout': 120, 'max_cost': 2.00},
            'deduplicate': True,
            'filter_low_confidence': True
        }
    
    def analyze(self, repo_path, repository_info=None):
        """
        Run complete security analysis
        Returns: findings (list)
        """
        logger.info("=" * 70)
        logger.info("Starting CodeT5Analyzer Analysis")
        logger.info(f"Repository: {repo_path}")
        logger.info(f"Configuration: {self._get_config_summary()}")
        logger.info("=" * 70)
        
        findings, metrics = self.orchestrator.analyze(repo_path, repository_info)
        
        logger.info("=" * 70)
        logger.info("CodeT5Analyzer Analysis Complete")
        logger.info(f"Total Findings: {len(findings)}")
        logger.info(f"Execution Time: {metrics.get('total_time', 0):.1f}s")
        logger.info("=" * 70)
        
        return findings
    
    def _get_config_summary(self):
        """Get human-readable config summary"""
        enabled = []
        for name, cfg in self.config.items():
            if isinstance(cfg, dict) and cfg.get('enabled'):
                enabled.append(name.replace('_', ' ').title())
        
        return ', '.join(enabled) if enabled else 'Basic (External Tools Only)'