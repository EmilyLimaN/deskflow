from datetime import datetime

from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

from deskflow.enums import TicketPriority, TicketStatus, UserRole

table = registry()


@table.mapped_as_dataclass
class User:
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    name: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]
    is_active: Mapped[bool]
    role: Mapped[UserRole] = mapped_column(default=UserRole.USER)
    created_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )

    created_tickets: Mapped[list['Ticket']] = relationship(
        init=False,
        cascade='all, delete-orphan',
        back_populates='requester',
        lazy='selectin',
        foreign_keys='Ticket.requester_id',
    )

    assigned_tickets: Mapped[list['Ticket']] = relationship(
        init=False,
        back_populates='assigne',
        lazy='selectin',
        foreign_keys='Ticket.assigned_to_id',
    )

    authored_comments: Mapped[list['TicketComment']] = relationship(
        init=False, back_populates='author', lazy='selectin'
    )


@table.mapped_as_dataclass
class Ticket:
    __tablename__ = 'tickets'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    title: Mapped[str]
    description: Mapped[str]
    requester_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    status: Mapped[TicketStatus]
    priority: Mapped[TicketPriority]
    assigned_to_id: Mapped[int | None] = mapped_column(
        ForeignKey('users.id'), default=None, nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )

    requester: Mapped['User'] = relationship(
        init=False,
        back_populates='created_tickets',
        foreign_keys=[requester_id],
    )

    assigne: Mapped['User | None'] = relationship(
        init=False,
        back_populates='assigned_tickets',
        foreign_keys=[assigned_to_id],
    )

    ticket_comments: Mapped[list['TicketComment']] = relationship(
        init=False,
        cascade='all, delete-orphan',
        back_populates='ticket',
        lazy='selectin',
    )


@table.mapped_as_dataclass
class TicketComment:
    __tablename__ = 'tickets_comments'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    message: Mapped[str]
    is_internal: Mapped[bool]
    created_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now()
    )

    ticket_id: Mapped[int] = mapped_column(ForeignKey('tickets.id'))

    author_id: Mapped[int] = mapped_column(ForeignKey('users.id'))

    ticket: Mapped['Ticket'] = relationship(
        init=False, back_populates='ticket_comments'
    )

    author: Mapped['User'] = relationship(
        init=False, back_populates='authored_comments'
    )
