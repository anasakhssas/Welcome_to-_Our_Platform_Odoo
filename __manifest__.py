{
    "name": "My Website",
    "version": "1.0",
    "category": "Website",
    "depends": ["website"],
    "data": [
        "views/templates.xml",
        "views/menu.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "my_website/static/src/scss/styles.scss",
            "my_website/static/src/js/main.js",
        ],
    },
    "application": False,
    "installable": True,
}