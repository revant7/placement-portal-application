"""add student profile photo

Revision ID: 9f1f0d4e2c3b
Revises: fafd420c640c
Create Date: 2026-08-05 21:20:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = '9f1f0d4e2c3b'
down_revision = 'fafd420c640c'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('student_profiles', schema=None) as batch_op:
        batch_op.add_column(sa.Column('profile_photo_path', sa.String(length=255), nullable=True))


def downgrade():
    with op.batch_alter_table('student_profiles', schema=None) as batch_op:
        batch_op.drop_column('profile_photo_path')
