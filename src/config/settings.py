# Configuration settings for the AI Cybersecurity Subnet Analyzer

# Subnet configuration settings
SUBNET_MAX_NODES = 1000
SUBNET_MIN_NODES = 10
SUBNET_REWARD_MECHANISM = 'dynamic'  # Options: 'static', 'dynamic'
SYBIL_RESISTANCE_ENABLED = True

# AI model configuration settings
AI_MODEL_TYPE = 'neural_network'  # Options: 'decision_tree', 'neural_network', 'svm'
AI_TRAINING_EPOCHS = 50
AI_BATCH_SIZE = 32
AI_LEARNING_RATE = 0.001

# Logging configuration
LOGGING_LEVEL = 'INFO'  # Options: 'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
LOGGING_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'
LOGGING_FILE = 'ai_cybersecurity_subnet_analyzer.log'

# Other configurations
ENABLE_VULNERABILITY_SCANNING = True
VULNERABILITY_SCAN_INTERVAL = 60  # in seconds
