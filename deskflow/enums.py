from enum import StrEnum


class UserRole(StrEnum):
    USER = 'user'
    AGENT = 'agent'
    admin = 'admin'


class TicketStatus(StrEnum):
    OPEN = 'open'
    IN_PROGRESS = 'in_progress'
    CLOSED = 'closed'


class TicketPriority(StrEnum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
