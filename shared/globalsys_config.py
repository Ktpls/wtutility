import logging

DefaultGlobalSysLoggerName = "GLOBAL_SYS_LOGGER"
queueBulletinMaxSize = 0
loggingFormat = "%(asctime)s - %(levelname)s - %(message)s"
bulletinLogFormat = "%(message)s"
loggingLevel = logging.DEBUG
logFilePath = "asset/log/"
lowPriorityTaskPeriod = 0.1
url8111="http://127.0.0.1:9222"