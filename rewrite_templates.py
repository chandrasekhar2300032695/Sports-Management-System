from pathlib import Path

root = Path('.')
files = {
    'templates/base.html': '''{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Premium sports event management interface.">
    <title>{% block title %}Sports Event Management{% endblock %}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" integrity="sha512-yH9IL4LkQkpiD6WO+gwljBeGZow9F3blpVzUyl3G+bKg0+gR6ckKmPAF7i6kT6GRBM8ohaqE8bPqD7y5d4jSWw==" crossorigin="anonymous" referrerpolicy="no-referrer" />
    <link rel="stylesheet" href="{% static 'css/theme.css' %}">
    <script defer src="{% static 'js/theme.js' %}"></script>
</head>
<body class="page-body">
    <div id="page-loader" class="page-loader" aria-hidden="true">
        <div class="spinner"></div>
    </div>
    <div class="page-shell">
        {% block nav %}{% endblock %}

        <main class="page-content">
            {% if messages %}
            <section class="message-panel" aria-live="polite">
                {% for message in messages %}
                    <article class="message message-{{ message.tags }}">
                        <span class="message-icon">&#9889;</span>
                        <div>
                            <p class="message-title">{{ message.level_tag|capfirst }}</p>
                            <p>{{ message }}</p>
                        </div>
                    </article>
                {% endfor %}
            </section>
            {% endif %}

            {% block content %}{% endblock %}
        </main>

        {% include 'components/footer.html' %}
    </div>
</body>
</html>
''',
    'templates/components/footer.html': '''<footer class="site-footer">
    <div class="footer-inner">
        <p>Sports Event Management System &copy; 2026</p>
        <p>Built for clean performance, responsive display, and modern sports workflows.</p>
    </div>
</footer>
''',
    'templates/navbar/projectnavbar.html': '''{% load static %}
<header class="site-header">
    <a class="brand" href="{% url 'projecthomepage' %}">Sports Event Management</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="project-navigation">
        <span class="fas fa-bars"></span>
    </button>
    <nav id="project-navigation" class="site-nav" aria-label="Primary navigation">
        <ul class="nav-list">
            <li><a href="{% url 'projecthomepage' %}">Home</a></li>
            <li><a href="{% url 'player_list' %}">Players</a></li>
            <li><a href="{% url 'event_list' %}">Events</a></li>
            <li><a href="{% url 'add_player' %}">Add Player</a></li>
            <li><a href="{% url 'add_event' %}">Add Event</a></li>
        </ul>
        <div class="nav-actions">
            {% if user.is_authenticated %}
                <span class="nav-tag">Welcome, {{ user.username }}</span>
                <a class="nav-button" href="{% url 'logout' %}">Logout</a>
            {% else %}
                <a class="nav-button" href="{% url 'loginpagecall' %}">Login</a>
                <a class="nav-button nav-button-secondary" href="{% url 'registerpagecall' %}">Register</a>
            {% endif %}
        </div>
    </nav>
</header>
''',
    'templates/navbar/usernavbar.html': '''{% load static %}
<header class="site-header">
    <a class="brand" href="{% url 'userapp:userhomepage' %}">User Dashboard</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="user-navigation">
        <span class="fas fa-bars"></span>
    </button>
    <nav id="user-navigation" class="site-nav" aria-label="User navigation">
        <ul class="nav-list">
            <li><a href="{% url 'userapp:userhomepage' %}">Home</a></li>
            <li><a href="{% url 'userapp:events_without_scores' %}">Upcoming Events</a></li>
            <li><a href="{% url 'userapp:updated_scores' %}">Scores</a></li>
        </ul>
        <div class="nav-actions">
            {% if user.is_authenticated %}
                <span class="nav-tag">Welcome, {{ user.username }}</span>
                <a class="nav-button" href="{% url 'logout' %}">Logout</a>
            {% else %}
                <a class="nav-button" href="{% url 'loginpagecall' %}">Login</a>
                <a class="nav-button nav-button-secondary" href="{% url 'registerpagecall' %}">Register</a>
            {% endif %}
        </div>
    </nav>
</header>
''',
    'templates/navbar/playernavbar.html': '''{% load static %}
<header class="site-header">
    <a class="brand" href="{% url 'playerapp:playerhomepage' %}">Player Dashboard</a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="player-navigation">
        <span class="fas fa-bars"></span>
    </button>
    <nav id="player-navigation" class="site-nav" aria-label="Player navigation">
        <ul class="nav-list">
            <li><a href="{% url 'playerapp:playerhomepage' %}">Home</a></li>
            <li><a href="{% url 'playerapp:updated_scores' %}">Completed Events</a></li>
            <li><a href="{% url 'playerapp:events_without_scores' %}">Incomplete Events</a></li>
            <li><a href="{% url 'playerapp:add_stats' %}">Add Stats</a></li>
            <li><a href="{% url 'playerapp:add_remarks' %}">Add Remarks</a></li>
        </ul>
        <div class="nav-actions">
            {% if user.is_authenticated %}
                <span class="nav-tag">Welcome, {{ user.username }}</span>
                <a class="nav-button" href="{% url 'logout' %}">Logout</a>
            {% else %}
                <a class="nav-button" href="{% url 'loginpagecall' %}">Login</a>
                <a class="nav-button nav-button-secondary" href="{% url 'registerpagecall' %}">Register</a>
            {% endif %}
        </div>
    </nav>
</header>
''',
    'templates/adminapp/projecthomepage.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Home - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="hero-panel">
    <div class="hero-copy">
        <p class="eyebrow">Pro sports coordination</p>
        <h1>Deliver championship-level event management</h1>
        <p class="hero-text">Track players, manage events, update scores, and review results with a modern, responsive dashboard built for performance.</p>
        <div class="hero-actions">
            <a class="btn btn-primary" href="{% url 'player_list' %}">View Players</a>
            <a class="btn btn-secondary" href="{% url 'event_list' %}">View Events</a>
        </div>
    </div>
    <div class="hero-cards">
        <article class="mini-card">
            <span class="mini-card-icon fas fa-user"></span>
            <h3>Fast player management</h3>
            <p>Quickly add and review player registrations with structured profiles.</p>
        </article>
        <article class="mini-card">
            <span class="mini-card-icon fas fa-trophy"></span>
            <h3>Smart event workflow</h3>
            <p>Keep scorecards clean and event data easy to navigate on any device.</p>
        </article>
        <article class="mini-card">
            <span class="mini-card-icon fas fa-chart-line"></span>
            <h3>Performance dashboards</h3>
            <p>See results clearly, maintain strong readability, and minimize visual clutter.</p>
        </article>
    </div>
</section>
{% endblock %}
''',
    'templates/adminapp/loginpage.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Login - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="auth-panel">
    <div class="auth-card">
        <div class="auth-header">
            <h2>Sign in</h2>
            <p>Access the admin dashboard with your account credentials.</p>
        </div>
        <form action="{% url 'userloginlogic' %}" method="post" class="form-grid">
            {% csrf_token %}
            <label for="username">Username</label>
            <input type="text" id="username" name="username" placeholder="Enter username" required>
            <label for="password">Password</label>
            <input type="password" id="password" name="password" placeholder="Enter password" required>
            <button class="btn btn-primary" type="submit">Login</button>
        </form>
    </div>
</section>
{% endblock %}
''',
    'templates/adminapp/registerpage.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Register - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="auth-panel">
    <div class="auth-card">
        <div class="auth-header">
            <h2>Create account</h2>
            <p>Register as a player or user and begin using the management system.</p>
        </div>
        <form action="{% url 'userregisterlogic' %}" method="post" class="form-grid">
            {% csrf_token %}
            <label for="username">Username</label>
            <input type="text" id="username" name="username" placeholder="Username" required>
            <label for="first_name">First Name</label>
            <input type="text" id="first_name" name="first_name" placeholder="First Name" required>
            <label for="last_name">Last Name</label>
            <input type="text" id="last_name" name="last_name" placeholder="Last Name" required>
            <label for="email">Email</label>
            <input type="email" id="email" name="email" placeholder="Email" required>
            <label for="password">Password</label>
            <input type="password" id="password" name="password" placeholder="Password" required>
            <label for="password1">Confirm Password</label>
            <input type="password" id="password1" name="password1" placeholder="Confirm Password" required>
            <button class="btn btn-primary" type="submit">Register</button>
        </form>
    </div>
</section>
{% endblock %}
''',
    'templates/adminapp/add_player.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Add Player - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="form-panel">
    <div class="panel-header">
        <h2>Add Player</h2>
        <p>Register a new player into the event system with a clean profile entry.</p>
    </div>
    <form method="post" class="form-grid">
        {% csrf_token %}
        <label for="player_id">Player ID</label>
        <input type="text" id="player_id" name="player_id" placeholder="Player ID" required>
        <label for="player_name">Player Name</label>
        <input type="text" id="player_name" name="player_name" placeholder="Player Name" required>
        <button class="btn btn-primary" type="submit">Add Player</button>
    </form>
</section>
{% endblock %}
''',
    'templates/adminapp/add_event.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Add Event - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="form-panel">
    <div class="panel-header">
        <h2>Create Event</h2>
        <p>Assign players and coaches to a new event with a modern event planner layout.</p>
    </div>
    <form method="post" class="form-grid">
        {% csrf_token %}
        <label for="player1">Player 1</label>
        <select id="player1" name="player1" required>
            {% for player in players %}
                <option value="{{ player.id }}">{{ player.player_name }}</option>
            {% endfor %}
        </select>
        <label for="coach1">Coach 1</label>
        <input type="text" id="coach1" name="coach1" placeholder="First coach" required>
        <label for="player2">Player 2</label>
        <select id="player2" name="player2" required>
            {% for player in players %}
                <option value="{{ player.id }}">{{ player.player_name }}</option>
            {% endfor %}
        </select>
        <label for="coach2">Coach 2</label>
        <input type="text" id="coach2" name="coach2" placeholder="Second coach" required>
        <button class="btn btn-primary" type="submit">Create Event</button>
    </form>
</section>
{% endblock %}
''',
    'templates/adminapp/event_list.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Events - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Upcoming Events</h2>
        <p>Review event entries and update scores quickly from the dashboard.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Event</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody>
                {% for event in events %}
                <tr>
                    <td>{{ event }}</td>
                    <td><a class="btn btn-secondary" href="{% url 'update_score' event.id %}">Update Score</a></td>
                </tr>
                {% empty %}
                <tr><td colspan="2">No events found yet.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'templates/adminapp/player_list.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Players - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Player Directory</h2>
        <p>Browse all registered players and review their profile IDs.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Player ID</th>
                    <th>Name</th>
                </tr>
            </thead>
            <tbody>
                {% for player in players %}
                <tr>
                    <td>{{ player.player_id }}</td>
                    <td>{{ player.player_name }}</td>
                </tr>
                {% empty %}
                <tr><td colspan="2">No players have been added yet.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'templates/adminapp/update_score.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Update Score - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/projectnavbar.html' %}{% endblock %}
{% block content %}
<section class="form-panel">
    <div class="panel-header">
        <h2>Update Score</h2>
        <p>Submit the latest game performance for both participants.</p>
    </div>
    <form method="post" class="form-grid">
        {% csrf_token %}
        <div class="field-group">
            <label>Event</label>
            <p class="field-description">{{ event }}</p>
        </div>
        <label for="player1_round1">Player 1 Round 1</label>
        <input type="number" id="player1_round1" name="player1_round1" required>
        <label for="player1_round2">Player 1 Round 2</label>
        <input type="number" id="player1_round2" name="player1_round2" required>
        <label for="player1_round3">Player 1 Round 3</label>
        <input type="number" id="player1_round3" name="player1_round3" required>
        <label for="player2_round1">Player 2 Round 1</label>
        <input type="number" id="player2_round1" name="player2_round1" required>
        <label for="player2_round2">Player 2 Round 2</label>
        <input type="number" id="player2_round2" name="player2_round2" required>
        <label for="player2_round3">Player 2 Round 3</label>
        <input type="number" id="player2_round3" name="player2_round3" required>
        <button class="btn btn-primary" type="submit">Save Scores</button>
    </form>
</section>
{% endblock %}
''',
    'templates/userapp/userhomepage.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}User Home - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/usernavbar.html' %}{% endblock %}
{% block content %}
<section class="hero-panel hero-panel--compact">
    <div class="hero-copy">
        <p class="eyebrow">Welcome back</p>
        <h1>Stay updated on the latest events and scores.</h1>
        <p class="hero-text">As a user, you can explore scheduled events and review completed scorecards with reliable clarity.</p>
        <div class="hero-actions">
            <a class="btn btn-primary" href="{% url 'userapp:events_without_scores' %}">View Events</a>
            <a class="btn btn-secondary" href="{% url 'userapp:updated_scores' %}">View Scores</a>
        </div>
    </div>
</section>
{% endblock %}
''',
    'templates/userapp/events_without_scores.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Upcoming Events - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/usernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Upcoming Events</h2>
        <p>See the events that are ready to begin and stay ahead with scheduling details.</p>
    </div>
    <div class="card-grid">
        {% for event in events %}
        <article class="info-card">
            <p>{{ event }}</p>
        </article>
        {% empty %}
        <article class="info-card">
            <p>No upcoming events are available at the moment.</p>
        </article>
        {% endfor %}
    </div>
</section>
{% endblock %}
''',
    'templates/userapp/updated_scores.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Scores - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/usernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Scoreboard</h2>
        <p>Browse updated results from all completed match entries.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Event</th>
                    <th>Player 1 R1</th>
                    <th>Player 1 R2</th>
                    <th>Player 1 R3</th>
                    <th>Player 2 R1</th>
                    <th>Player 2 R2</th>
                    <th>Player 2 R3</th>
                </tr>
            </thead>
            <tbody>
                {% for score in scores %}
                <tr>
                    <td>{{ score.event }}</td>
                    <td>{{ score.player1_round1 }}</td>
                    <td>{{ score.player1_round2 }}</td>
                    <td>{{ score.player1_round3 }}</td>
                    <td>{{ score.player2_round1 }}</td>
                    <td>{{ score.player2_round2 }}</td>
                    <td>{{ score.player2_round3 }}</td>
                </tr>
                {% empty %}
                <tr><td colspan="7">No scores are available yet.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/playerhomepage.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Player Home - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="hero-panel hero-panel--compact">
    <div class="hero-copy">
        <p class="eyebrow">Player dashboard</p>
        <h1>Track your results and stay competition ready.</h1>
        <p class="hero-text">Add remarks, update stats, and quickly access your match history from one refined interface.</p>
        <div class="hero-actions">
            <a class="btn btn-primary" href="{% url 'playerapp:player_stats' %}">My Stats</a>
            <a class="btn btn-secondary" href="{% url 'playerapp:player_remarks' %}">My Remarks</a>
        </div>
    </div>
    <div class="hero-cards">
        <article class="mini-card">
            <span class="mini-card-icon fas fa-dumbbell"></span>
            <h3>Performance view</h3>
            <p>Review every event with crisp score breakdowns and targets.</p>
        </article>
        <article class="mini-card">
            <span class="mini-card-icon fas fa-comment-dots"></span>
            <h3>Personal notes</h3>
            <p>Keep coach feedback and remarks organized in one place.</p>
        </article>
        <article class="mini-card">
            <span class="mini-card-icon fas fa-calendar-check"></span>
            <h3>Event readiness</h3>
            <p>Find upcoming matches and manage your training plan.</p>
        </article>
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/events_list.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Player Events - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Event Summary</h2>
        <p>Completed and pending events with a clean performance-focused layout.</p>
    </div>
    <div class="grid-stack">
        <div class="grid-column">
            <h3>Completed Events</h3>
            {% for event in completed_events %}
            <article class="info-card">
                <p>{{ event }}<br><small>Score details available.</small></p>
            </article>
            {% empty %}
            <article class="info-card"><p>No completed events found.</p></article>
            {% endfor %}
        </div>
        <div class="grid-column">
            <h3>Incomplete Events</h3>
            {% for event in incomplete_events %}
            <article class="info-card">
                <p>{{ event }}</p>
            </article>
            {% empty %}
            <article class="info-card"><p>No incomplete events available.</p></article>
            {% endfor %}
        </div>
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/events_without_scores.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Pending Events - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Pending Events</h2>
        <p>Events without complete score entries are shown here for quick reference.</p>
    </div>
    <div class="card-grid">
        {% for event in events %}
        <article class="info-card">
            <p>{{ event }}</p>
        </article>
        {% empty %}
        <article class="info-card">
            <p>All events are up to date.</p>
        </article>
        {% endfor %}
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/add_stats.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Add Stats - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="form-panel">
    <div class="panel-header">
        <h2>Add Stats</h2>
        <p>Submit your latest training or match score in seconds.</p>
    </div>
    <form method="post" class="form-grid">
        {% csrf_token %}
        <label for="date">Date</label>
        <input type="date" id="date" name="date" required>
        <label for="score">Score</label>
        <input type="number" id="score" name="score" placeholder="Enter score" required>
        <button class="btn btn-primary" type="submit">Save Stats</button>
    </form>
</section>
{% endblock %}
''',
    'templates/playerapp/add_remarks.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Add Remarks - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="form-panel">
    <div class="panel-header">
        <h2>Add Remarks</h2>
        <p>Capture feedback, notes, and improvement areas with a tidy remarks form.</p>
    </div>
    <form method="post" class="form-grid">
        {% csrf_token %}
        <label for="date">Date</label>
        <input type="date" id="date" name="date" required>
        <label for="remark">Remark</label>
        <textarea id="remark" name="remark" rows="4" placeholder="Write your remark" required></textarea>
        <button class="btn btn-primary" type="submit">Add Remark</button>
    </form>
</section>
{% endblock %}
''',
    'templates/playerapp/player_stats.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}My Stats - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>My Stats</h2>
        <p>Track your historical performance with a simple time-series view.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Date</th>
                    <th>Score</th>
                </tr>
            </thead>
            <tbody>
                {% for stat in stats %}
                <tr>
                    <td>{{ stat.date }}</td>
                    <td>{{ stat.score }}</td>
                </tr>
                {% empty %}
                <tr><td colspan="2">No stats recorded yet.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/player_remarks.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}My Remarks - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>My Remarks</h2>
        <p>Review the latest feedback and notes from your training sessions.</p>
    </div>
    <div class="card-grid">
        {% for remark in remarks %}
        <article class="info-card">
            <p><strong>{{ remark.date }}</strong><br>{{ remark.remark }}</p>
        </article>
        {% empty %}
        <article class="info-card"><p>No remarks available yet.</p></article>
        {% endfor %}
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/remarks.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Remarks - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Remarks</h2>
        <p>Organized commentary from your recent activities and events.</p>
    </div>
    <div class="card-grid">
        {% for remark in remarks %}
        <article class="info-card">
            <p><strong>{{ remark.date }}</strong><br>{{ remark.remark }}</p>
        </article>
        {% empty %}
        <article class="info-card"><p>No remarks to display.</p></article>
        {% endfor %}
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/stats.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Stats - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Stats</h2>
        <p>Quick access to recorded scores and performance snapshots.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Date</th>
                    <th>Score</th>
                </tr>
            </thead>
            <tbody>
                {% for stat in stats %}
                <tr>
                    <td>{{ stat.date }}</td>
                    <td>{{ stat.score }}</td>
                </tr>
                {% empty %}
                <tr><td colspan="2">No stats available.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'templates/playerapp/updated_scores.html': '''{% extends 'base.html' %}
{% load static %}
{% block title %}Updated Scores - Sports Management{% endblock %}
{% block nav %}{% include 'navbar/playernavbar.html' %}{% endblock %}
{% block content %}
<section class="list-panel">
    <div class="panel-header">
        <h2>Updated Scores</h2>
        <p>See the latest completed event results in a modern scoring table.</p>
    </div>
    <div class="table-wrap">
        <table class="data-table">
            <thead>
                <tr>
                    <th>Event</th>
                    <th>P1 R1</th>
                    <th>P1 R2</th>
                    <th>P1 R3</th>
                    <th>P2 R1</th>
                    <th>P2 R2</th>
                    <th>P2 R3</th>
                </tr>
            </thead>
            <tbody>
                {% for score in scores %}
                <tr>
                    <td>{{ score.event }}</td>
                    <td>{{ score.player1_round1 }}</td>
                    <td>{{ score.player1_round2 }}</td>
                    <td>{{ score.player1_round3 }}</td>
                    <td>{{ score.player2_round1 }}</td>
                    <td>{{ score.player2_round2 }}</td>
                    <td>{{ score.player2_round3 }}</td>
                </tr>
                {% empty %}
                <tr><td colspan="7">No updated scores available.</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</section>
{% endblock %}
''',
    'static/css/theme.css': '''/* Theme styles for the sports project */
:root {
    color-scheme: dark;
    --bg: #05070c;
    --surface: #101623;
    --surface-alt: #131a26;
    --panel: #17202f;
    --text: #e8edf4;
    --muted: #9aa4b6;
    --accent: #4bd37a;
    --accent-soft: rgba(75, 211, 122, 0.16);
    --accent-strong: #22b56d;
    --border: rgba(255, 255, 255, 0.08);
    --shadow: 0 24px 80px rgba(0, 0, 0, 0.32);
    --radius: 22px;
    --radius-sm: 12px;
    --max-width: 1320px;
}
* {
    box-sizing: border-box;
}
html {
    scroll-behavior: smooth;
}
body {
    margin: 0;
    min-height: 100vh;
    font-family: 'Inter', sans-serif;
    background: radial-gradient(circle at top, rgba(75, 211, 122, 0.13), transparent 30%), linear-gradient(180deg, #070b12 0%, #020408 100%);
    color: var(--text);
}
button, input, select, textarea {
    font: inherit;
}
.page-body {
    position: relative;
}
.page-shell {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}
.page-content {
    flex: 1;
    width: min(1150px, calc(100% - 2rem));
    margin: 0 auto;
    padding: 2rem 0 3rem;
}
.site-header {
    position: sticky;
    top: 0;
    z-index: 30;
    background: rgba(6, 11, 19, 0.92);
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    backdrop-filter: blur(18px);
}
.site-header .brand {
    display: inline-flex;
    align-items: center;
    gap: 0.75rem;
    color: var(--accent);
    text-decoration: none;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: 0.06em;
    padding: 1rem 0;
}
.site-header .brand::before {
    content: '\f091';
    font-family: 'Font Awesome 6 Free';
    font-weight: 900;
    margin-right: 0.45rem;
}
.site-header .site-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    flex-wrap: wrap;
    padding: 0 0 1rem;
}
.nav-list {
    display: flex;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin: 0;
    padding: 0;
    list-style: none;
}
.nav-list li {
    min-width: max-content;
}
.nav-list a {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    color: var(--text);
    text-decoration: none;
    padding: 0.85rem 1rem;
    border-radius: 999px;
    transition: background 0.25s ease, color 0.25s ease, transform 0.25s ease;
}
.nav-list a:hover,
.nav-list a:focus-visible {
    background: rgba(75, 211, 122, 0.16);
    color: var(--accent);
    transform: translateY(-1px);
}
.nav-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
    align-items: center;
}
.nav-tag {
    color: var(--muted);
    padding: 0.75rem 1rem;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.04);
}
.nav-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    padding: 0.9rem 1.2rem;
    border-radius: 999px;
    border: 1px solid rgba(75, 211, 122, 0.35);
    color: var(--text);
    background: rgba(255, 255, 255, 0.04);
    text-decoration: none;
    transition: background 0.25s ease, border-color 0.25s ease;
}
.nav-button:hover,
.nav-button:focus-visible {
    background: rgba(75, 211, 122, 0.14);
    border-color: var(--accent);
}
.nav-button-secondary {
    background: var(--accent);
    color: #071118;
}
.nav-toggle {
    display: none;
    border: none;
    background: transparent;
    color: var(--text);
    font-size: 1.2rem;
    cursor: pointer;
}
.hero-panel,
.form-panel,
.list-panel {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: var(--radius);
    box-shadow: var(--shadow);
    padding: 2rem;
    backdrop-filter: blur(18px);
}
.hero-panel {
    display: grid;
    gap: 2rem;
    grid-template-columns: 1.6fr 1.2fr;
    align-items: center;
}
.hero-panel--compact {
    grid-template-columns: 1fr;
}
.hero-copy {
    max-width: 55rem;
}
.eyebrow {
    margin: 0 0 0.75rem;
    color: var(--accent);
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.18em;
}
.hero-panel h1,
.panel-header h2 {
    margin: 0;
    font-size: clamp(2rem, 2.2vw, 3.7rem);
    line-height: 1.05;
}
.hero-text,
.panel-header p,
.info-card p,
.field-description {
    margin: 1rem 0 0;
    color: var(--muted);
    line-height: 1.75;
}
.hero-actions,
.button-row {
    display: flex;
    flex-wrap: wrap;
    gap: 1rem;
    margin-top: 1.5rem;
}
.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.6rem;
    padding: 0.95rem 1.3rem;
    border-radius: 999px;
    border: none;
    font-weight: 700;
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}
.btn:hover,
.btn:focus-visible {
    transform: translateY(-1px);
    box-shadow: 0 18px 35px rgba(75, 211, 122, 0.18);
}
.btn-primary {
    color: #071118;
    background: var(--accent);
}
.btn-secondary {
    color: var(--text);
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.12);
}
.mini-card,
.info-card,
.auth-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: var(--radius-sm);
    padding: 1.75rem;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.18);
}
.mini-card {
    display: grid;
    gap: 1rem;
}
.mini-card-icon {
    width: 3rem;
    height: 3rem;
    display: grid;
    place-items: center;
    border-radius: 1rem;
    color: var(--accent);
    background: rgba(75, 211, 122, 0.12);
    font-size: 1.25rem;
}
.auth-panel,
.form-panel,
.list-panel {
    margin-top: 1.5rem;
}
.auth-card,
.form-grid,
.data-table {
    width: 100%;
}
.auth-card {
    max-width: 560px;
    margin: 0 auto;
}
.auth-header {
    margin-bottom: 1.75rem;
}
.auth-header h2 {
    font-size: clamp(2rem, 2.4vw, 2.6rem);
    margin-bottom: 0.5rem;
}
.form-grid {
    display: grid;
    gap: 1rem;
}
.form-grid label {
    color: var(--text);
    font-weight: 600;
}
.form-grid input,
.form-grid select,
.form-grid textarea {
    width: 100%;
    padding: 1rem 1.1rem;
    border-radius: 1rem;
    border: 1px solid rgba(255, 255, 255, 0.1);
    background: rgba(255, 255, 255, 0.04);
    color: var(--text);
    outline: none;
    transition: border-color 0.25s ease, background 0.25s ease;
}
.form-grid input:focus,
.form-grid select:focus,
.form-grid textarea:focus {
    border-color: var(--accent);
    background: rgba(255, 255, 255, 0.08);
}
.field-group {
    display: grid;
    gap: 0.5rem;
}
.field-description {
    margin: 0;
    color: var(--muted);
}
.table-wrap {
    overflow-x: auto;
}
.data-table {
    width: 100%;
    border-collapse: collapse;
    min-width: 640px;
}
.data-table th,
.data-table td {
    padding: 1rem 1.1rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    text-align: left;
}
.data-table th {
    color: var(--accent);
    font-weight: 700;
    letter-spacing: 0.02em;
}
.data-table tbody tr:hover {
    background: rgba(75, 211, 122, 0.08);
}
.card-grid,
.grid-stack {
    display: grid;
    gap: 1rem;
}
.card-grid {
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
}
.grid-stack {
    grid-template-columns: 1fr 1fr;
}
.grid-column h3 {
    margin-top: 0;
    margin-bottom: 1rem;
    color: var(--accent);
}
.panel-header {
    margin-bottom: 1.5rem;
}
.panel-header p {
    margin: 0.85rem 0 0;
}
.site-footer {
    border-top: 1px solid rgba(255, 255, 255, 0.06);
    padding: 1.5rem 0;
    text-align: center;
    color: var(--muted);
    background: rgba(6, 11, 19, 0.94);
}
.footer-inner {
    width: min(1150px, calc(100% - 2rem));
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
}
.message-panel {
    display: grid;
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.message {
    display: grid;
    grid-template-columns: auto 1fr;
    gap: 1rem;
    padding: 1rem 1.25rem;
    border-radius: 1rem;
    background: rgba(75, 211, 122, 0.08);
    border: 1px solid rgba(75, 211, 122, 0.2);
}
.message.error {
    background: rgba(222, 106, 106, 0.12);
    border-color: rgba(222, 106, 106, 0.25);
}
.message .message-title {
    margin: 0;
    font-weight: 700;
}
.message-icon {
    display: grid;
    place-items: center;
    width: 2.75rem;
    height: 2.75rem;
    border-radius: 1rem;
    background: rgba(75, 211, 122, 0.16);
}
.page-loader {
    position: fixed;
    inset: 0;
    z-index: 9999;
    background: rgba(7, 10, 18, 0.88);
    display: grid;
    place-items: center;
    transition: opacity 0.3s ease, visibility 0.3s ease;
}
.page-loader.hidden {
    opacity: 0;
    visibility: hidden;
}
.spinner {
    width: 3rem;
    height: 3rem;
    border: 4px solid rgba(255, 255, 255, 0.1);
    border-top-color: var(--accent);
    border-radius: 50%;
    animation: spin 1s linear infinite;
}
@keyframes spin {
    to { transform: rotate(360deg); }
}
@media (max-width: 860px) {
    .hero-panel,
    .grid-stack {
        grid-template-columns: 1fr;
    }
}
@media (max-width: 710px) {
    .site-header .site-nav {
        flex-direction: column;
        align-items: stretch;
    }
    .nav-toggle {
        display: inline-flex;
    }
    .nav-list {
        display: none;
        flex-direction: column;
        width: 100%;
        gap: 0.25rem;
        margin-top: 1rem;
    }
    .site-header.nav-open .nav-list {
        display: flex;
    }
    .nav-actions {
        width: 100%;
        justify-content: stretch;
        margin-top: 1rem;
    }
}
@media (max-width: 520px) {
    .page-content {
        padding: 1.25rem 0 2rem;
    }
    .form-grid input,
    .form-grid select,
    .form-grid textarea,
    .nav-button,
    .nav-list a {
        width: 100%;
    }
}
''',
    'static/js/theme.js': '''window.addEventListener('DOMContentLoaded', function () {
    const loader = document.getElementById('page-loader');
    if (loader) {
        window.requestAnimationFrame(() => {
            setTimeout(() => loader.classList.add('hidden'), 250);
        });
    }

    const header = document.querySelector('.site-header');
    const toggle = document.querySelector('.nav-toggle');
    if (toggle && header) {
        toggle.addEventListener('click', function () {
            const expanded = this.getAttribute('aria-expanded') === 'true';
            this.setAttribute('aria-expanded', String(!expanded));
            header.classList.toggle('nav-open');
        });
    }
});
'''}

for path_str, content in files.items():
    path = root / path_str
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
print(f'Wrote {len(files)} files')
