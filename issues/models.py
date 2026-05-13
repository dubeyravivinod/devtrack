from abc import ABC, abstractmethod
from datetime import datetime


class BaseEntity(ABC):
    """Abstract base class for all entities."""
    
    @abstractmethod
    def validate(self):
        """Validate entity data. Must be implemented by subclasses."""
        pass

    def to_dict(self):
        """Convert entity to dictionary representation."""
        return {
            key: value
            for key, value in self.__dict__.items()
        }


class Reporter(BaseEntity):
    """Represents a person who files issues."""
    
    VALID_TEAMS = ['backend', 'frontend', 'devops', 'qa', 'design']
    
    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        """Validate reporter data."""
        if not self.name or self.name.strip() == '':
            raise ValueError('Name cannot be empty')
        if '@' not in self.email or '.' not in self.email:
            raise ValueError('Invalid email')
        if self.team not in self.VALID_TEAMS:
            raise ValueError(f'Team must be one of: {", ".join(self.VALID_TEAMS)}')


class Issue(BaseEntity):
    """Represents a bug report or task filed by a Reporter."""
    
    VALID_STATUSES = ['open', 'in_progress', 'resolved', 'closed']
    VALID_PRIORITIES = ['low', 'medium', 'high', 'critical']
    
    def __init__(self, id, title, description, status, priority, reporter_id, created_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id
        self.created_at = created_at or str(datetime.now())

    def validate(self):
        """Validate issue data."""
        if not self.title or self.title.strip() == '':
            raise ValueError('Title cannot be empty')
        if self.status not in self.VALID_STATUSES:
            raise ValueError(f'Status must be one of: {", ".join(self.VALID_STATUSES)}')
        if self.priority not in self.VALID_PRIORITIES:
            raise ValueError(f'Priority must be one of: {", ".join(self.VALID_PRIORITIES)}')

    def describe(self):
        """Return a formatted description of the issue."""
        return f"{self.title} [{self.priority}]"


class CriticalIssue(Issue):
    """Subclass for critical priority issues."""
    
    def describe(self):
        """Return urgent formatted description for critical issues."""
        return f"[URGENT] {self.title} — needs immediate attention"


class LowPriorityIssue(Issue):
    """Subclass for low priority issues."""
    
    def describe(self):
        """Return casual formatted description for low priority issues."""
        return f"{self.title} — low priority, handle when free"
