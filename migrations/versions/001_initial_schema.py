"""Initial YouLogiX database schema.

Revision ID: 001_initial_schema
Revises:
Create Date: 2026-12-18
"""

from alembic import op
import sqlalchemy as sa


revision = "001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "clients_expediteurs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.String(length=100), nullable=False),
        sa.Column("prenom", sa.String(length=100), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("telephone", sa.String(length=30), nullable=False),
        sa.Column("adresse", sa.String(length=255), nullable=False),
    )
    op.create_index("ix_clients_expediteurs_id", "clients_expediteurs", ["id"])
    op.create_index("ix_clients_expediteurs_email", "clients_expediteurs", ["email"])

    op.create_table(
        "destinataires",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.String(length=100), nullable=False),
        sa.Column("prenom", sa.String(length=100), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("telephone", sa.String(length=30), nullable=False),
        sa.Column("adresse", sa.String(length=255), nullable=False),
    )
    op.create_index("ix_destinataires_id", "destinataires", ["id"])
    op.create_index("ix_destinataires_email", "destinataires", ["email"])

    op.create_table(
        "livreurs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.String(length=100), nullable=False),
        sa.Column("prenom", sa.String(length=100), nullable=False),
        sa.Column("telephone", sa.String(length=30), nullable=False),
        sa.Column("vehicule", sa.String(length=100), nullable=False),
        sa.Column("zone_assignee", sa.String(length=100), nullable=False),
    )
    op.create_index("ix_livreurs_id", "livreurs", ["id"])

    op.create_table(
        "zones",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.String(length=100), nullable=False),
        sa.Column("code_postal", sa.String(length=10), nullable=False),
    )
    op.create_index("ix_zones_id", "zones", ["id"])
    op.create_index("ix_zones_code_postal", "zones", ["code_postal"])

    op.create_table(
        "colis",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("description", sa.String(length=255), nullable=False),
        sa.Column("poids", sa.Float(), nullable=False),
        sa.Column("statut", sa.String(length=30), nullable=False, server_default="Créé"),
        sa.Column("id_livreur", sa.Integer(), sa.ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True),
        sa.Column("id_client_expediteur", sa.Integer(), sa.ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("id_destinataire", sa.Integer(), sa.ForeignKey("destinataires.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("id_zone", sa.Integer(), sa.ForeignKey("zones.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("ville_destination", sa.String(length=100), nullable=False),
    )
    op.create_index("ix_colis_id", "colis", ["id"])

    op.create_table(
        "historiques_statut",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("id_colis", sa.Integer(), sa.ForeignKey("colis.id", ondelete="CASCADE"), nullable=False),
        sa.Column("ancien_statut", sa.String(length=30), nullable=True),
        sa.Column("nouveau_statut", sa.String(length=30), nullable=False),
        sa.Column("timestamp", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("id_livreur", sa.Integer(), sa.ForeignKey("livreurs.id", ondelete="SET NULL"), nullable=True),
    )
    op.create_index("ix_historiques_statut_id", "historiques_statut", ["id"])
    op.create_index("ix_historiques_statut_id_colis", "historiques_statut", ["id_colis"])


def downgrade() -> None:
    op.drop_table("historiques_statut")
    op.drop_table("colis")
    op.drop_table("zones")
    op.drop_table("livreurs")
    op.drop_table("destinataires")
    op.drop_table("clients_expediteurs")
