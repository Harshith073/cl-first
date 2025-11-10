#!/usr/bin/env python3
"""
Smart Budgeting App - CLI Tool
Provides command-line utilities for common operations
"""

import click
import sys
from app import create_app, db
from app.models.user import User
from app.models.expense import Expense


@click.group()
def cli():
    """Smart Budgeting App CLI"""
    pass


@cli.command()
def init_db():
    """Initialize the database"""
    app = create_app()
    with app.app_context():
        db.create_all()
        click.echo("✅ Database initialized successfully!")


@cli.command()
def reset_db():
    """Reset the database (WARNING: deletes all data)"""
    if click.confirm("⚠️  This will delete all data. Continue?"):
        app = create_app()
        with app.app_context():
            db.drop_all()
            db.create_all()
            click.echo("✅ Database reset successfully!")
    else:
        click.echo("❌ Operation cancelled")


@cli.command()
@click.option('--username', prompt=True, help='Username')
@click.option('--email', prompt=True, help='Email')
@click.option('--password', prompt=True, hide_input=True, help='Password')
def create_user(username, email, password):
    """Create a new user"""
    app = create_app()
    with app.app_context():
        if User.query.filter_by(username=username).first():
            click.echo(f"❌ User {username} already exists")
            sys.exit(1)

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo(f"✅ User {username} created successfully!")


@cli.command()
def list_users():
    """List all users"""
    app = create_app()
    with app.app_context():
        users = User.query.all()
        if not users:
            click.echo("No users found")
            return

        click.echo("\nUsers:")
        click.echo("-" * 60)
        for user in users:
            click.echo(f"ID: {user.id} | Username: {user.username} | Email: {user.email}")
        click.echo("-" * 60)


@cli.command()
@click.argument('username')
def delete_user(username):
    """Delete a user"""
    if click.confirm(f"⚠️  Delete user {username}?"):
        app = create_app()
        with app.app_context():
            user = User.query.filter_by(username=username).first()
            if not user:
                click.echo(f"❌ User {username} not found")
                sys.exit(1)

            db.session.delete(user)
            db.session.commit()
            click.echo(f"✅ User {username} deleted successfully!")
    else:
        click.echo("❌ Operation cancelled")


@cli.command()
def stats():
    """Show application statistics"""
    app = create_app()
    with app.app_context():
        user_count = User.query.count()
        expense_count = Expense.query.count()

        click.echo("\n📊 Application Statistics")
        click.echo("=" * 40)
        click.echo(f"Total Users:    {user_count}")
        click.echo(f"Total Expenses: {expense_count}")
        click.echo("=" * 40)


@cli.command()
def check_health():
    """Check application health"""
    app = create_app()
    with app.app_context():
        try:
            # Test database connection
            db.session.execute(db.text('SELECT 1'))
            click.echo("✅ Database: OK")

            # Test configuration
            if app.config.get('SECRET_KEY'):
                click.echo("✅ Configuration: OK")
            else:
                click.echo("⚠️  Configuration: Missing SECRET_KEY")

            click.echo("\n✅ Health check passed!")
        except Exception as e:
            click.echo(f"❌ Health check failed: {e}")
            sys.exit(1)


if __name__ == '__main__':
    cli()
