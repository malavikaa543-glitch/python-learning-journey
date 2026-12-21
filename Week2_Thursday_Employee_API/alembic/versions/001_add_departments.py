from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Add department_id to existing employees table
    op.add_column(
        "api_employees",
        sa.Column("department_id", sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        "fk_employee_department",
        "api_employees",
        "api_departments",
        ["department_id"],
        ["id"]
    )

def downgrade():

    op.drop_constraint(
        "fk_employee_department",
        "api_employees",
        type_="foreignkey"
    )

    op.drop_column("api_employees", "department_id")
