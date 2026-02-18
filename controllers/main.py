from odoo import http
from odoo.http import request

class MyWebsite(http.Controller):

    @http.route("/my", type="http", auth="public", website=True)
    def my_page(self, **kwargs):
        values = {
            "title": "Welcome to Our Platform",
            "subtitle": "Building the future with innovative solutions",
            "features": [
                {
                    "icon": "fa-rocket",
                    "title": "Fast Performance",
                    "description": "Lightning-fast response times and optimized processing"
                },
                {
                    "icon": "fa-shield-alt",
                    "title": "Secure & Reliable",
                    "description": "Enterprise-grade security with 99.9% uptime"
                },
                {
                    "icon": "fa-cogs",
                    "title": "Easy Integration",
                    "description": "Seamlessly connects with your existing tools"
                },
            ],
            "stats": [
                {"number": "10K+", "label": "Active Users"},
                {"number": "50+", "label": "Countries"},
                {"number": "99.9%", "label": "Uptime"},
                {"number": "24/7", "label": "Support"},
            ],
            "testimonials": [
                {
                    "text": "This platform transformed how we do business. Highly recommended!",
                    "author": "Sarah Johnson",
                    "position": "CEO, TechCorp"
                },
                {
                    "text": "Outstanding service and incredible results. Worth every penny.",
                    "author": "Michael Chen",
                    "position": "Director, Innovation Labs"
                },
            ],
        }
        return request.render("my_website.page_my_home", values)