# xaloAC
"""Initial migration

Revision ID: 001
Create Date: 2026-08-05
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.create_table('jobs',
        sa.Column('id', sa.String(36), primary_key=True),
        sa.Column('target_path', sa.String(1024), nullable=False),
        sa.Column('status', sa.String(50), default='pending'),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.Column('errors', sa.JSON(), default=list),
        sa.Column('metadata', sa.JSON(), default=dict),
    )
    
    op.create_table('results',
        sa.Column('id', sa.String(36), primary_key=True),
        sa.Column('job_id', sa.String(36), sa.ForeignKey('jobs.id', ondelete='CASCADE')),
        sa.Column('category', sa.String(100), nullable=False),
        sa.Column('records', sa.JSON(), default=list),
        sa.Column('summary', sa.JSON(), default=dict),
    )
    
    op.create_table('reports',
        sa.Column('id', sa.String(36), primary_key=True),
        sa.Column('job_id', sa.String(36), sa.ForeignKey('jobs.id', ondelete='CASCADE')),
        sa.Column('format', sa.String(50), nullable=False),
        sa.Column('path', sa.String(1024), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
    )

def downgrade():
    op.drop_table('reports')
    op.drop_table('results')
    op.drop_table('jobs')