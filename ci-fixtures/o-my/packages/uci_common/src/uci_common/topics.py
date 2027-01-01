"""C2-core topic constants (loaded before o-my-sim; must cover shared names)."""

# Entity / fusion
TOPIC_ENTITY = "uci.entity"
TOPIC_ENTITY_NOTIFICATION = "uci.entity.notification"
TOPIC_RAW_TRACK = "uci.raw.track"
TOPIC_SIGNAL_REPORT = "uci.signal.report"
TOPIC_CORRELATED_ENTITY = "uci.correlated.entity"
TOPIC_CORRELATED = TOPIC_CORRELATED_ENTITY
TOPIC_CORRELATION_EVENT = "uci.correlation.event"

# Platform / tasking
TOPIC_PLATFORM_STATUS = "uci.platform.status"
TOPIC_PLATFORM_ROUTE = "uci.platform.route"
TOPIC_TASK = "uci.task"
TOPIC_TASK_STATUS = "uci.task.status"
TOPIC_TASK_COMMAND = "uci.task.command"
TOPIC_TASK_CANCEL = "uci.task.cancel"

# Kill chain / scenario / advisor
TOPIC_KILLCHAIN = "uci.killchain.state"
TOPIC_THREAT_PICTURE = "uci.threat.picture"
TOPIC_SCENARIO_CLOCK = "uci.scenario.clock"
TOPIC_SCENARIO_EVENT = "uci.scenario.event"
TOPIC_AGENT_SUGGESTION = "uci.agent.suggestion"

# F2T2EA / OMS operator extensions
TOPIC_F2T2EA_STATE = "uci.f2t2ea.state"
TOPIC_TARGET_GENERATED = "uci.target.generated"
TOPIC_TARGET_ALLOCATED = "uci.target.allocated"
TOPIC_OMS_STATE = "uci.oms.state"
TOPIC_ROUTE_THREAT = "uci.route.threat"
TOPIC_THREAT_NOTIFICATION = "uci.threat.notification"
TOPIC_SERVICE_STATUS = "uci.service.status"

# Commlink
TOPIC_COMMLINK_INVENTORY = "uci.commlink.inventory"
TOPIC_COMMLINK_STATUS = "uci.commlink.status"
TOPIC_COMMLINK_RESERVATION = "uci.commlink.reservation"

# Mission plan (shared topic names with o-my-sim)
TOPIC_MISSION_PLAN = "uci.mission.plan"
TOPIC_ROUTE_PLAN = "uci.route.plan"
TOPIC_ROUTE = "uci.route"