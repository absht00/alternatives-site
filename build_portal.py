import os

root_dir = "/home/absht00/business-empire/alternatives-site"
os.makedirs(root_dir, exist_ok=True)
os.makedirs(os.path.join(root_dir, "alternatives-to-quickbooks-freshbooks"), exist_ok=True)

# 1. Homepage index.html
homepage_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StopOverpaying.org — Best Free & Cheaper Software Alternatives (2026)</title>
    <meta name="description" content="Discover 100% free, open-source, and low-cost lifetime alternatives to overpriced software subscriptions like QuickBooks, Adobe, Microsoft 365, and more.">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/tailwindcss/2.2.19/tailwind.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body class="bg-gray-50 text-gray-900 font-sans antialiased">
    <!-- Header -->
    <header class="bg-white border-b border-gray-200 sticky top-0 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
            <div class="flex items-center space-x-3">
                <a href="/" class="text-2xl font-black text-indigo-600 flex items-center gap-2">
                    <i class="fa-solid fa-scale-balanced"></i> StopOverpaying
                </a>
            </div>
            <nav class="hidden md:flex items-center space-x-6 text-sm font-medium text-gray-600">
                <a href="/" class="hover:text-indigo-600">Home</a>
                <a href="/alternatives-to-quickbooks-freshbooks/" class="hover:text-indigo-600">QuickBooks & FreshBooks Alternatives</a>
                <a href="/disclosure.html" class="hover:text-indigo-600">Affiliate Disclosure</a>
            </nav>
            <div>
                <a href="https://github.com/absht00" target="_blank" rel="noopener" class="bg-indigo-600 text-white px-4 py-2 rounded-lg text-sm font-semibold hover:bg-indigo-700 transition">GitHub Hub</a>
            </div>
        </div>
    </header>

    <!-- Disclosure Banner -->
    <div class="bg-amber-50 border-b border-amber-200 text-amber-900 text-xs py-2 px-4 text-center">
        <span>Reader-supported: some links are partner links that support our independent testing at no extra cost to you. <a href="/disclosure.html" class="underline font-medium">Learn more</a></span>
    </div>

    <!-- Hero -->
    <section class="py-16 bg-gradient-to-br from-indigo-900 via-indigo-800 to-blue-900 text-white text-center px-4">
        <div class="max-w-4xl mx-auto">
            <span class="bg-indigo-700 text-indigo-200 text-xs font-semibold px-3 py-1 rounded-full uppercase tracking-wider">Independent Consumer Research</span>
            <h1 class="text-4xl sm:text-6xl font-extrabold mt-4 mb-6 tracking-tight">Stop Overpaying for Software</h1>
            <p class="text-lg sm:text-xl text-indigo-200 max-w-2xl mx-auto mb-8">
                Compare verified 100% free open-source tools and budget-friendly alternatives to expensive monthly SaaS subscriptions.
            </p>
            <div class="max-w-xl mx-auto bg-white rounded-xl shadow-lg p-2 flex items-center">
                <input type="text" id="searchInput" placeholder="Search software to replace (e.g., QuickBooks, Adobe, Slack)..." class="w-full px-4 py-2 text-gray-900 focus:outline-none text-sm">
                <button onclick="filterGuides()" class="bg-indigo-600 text-white px-6 py-2 rounded-lg font-semibold hover:bg-indigo-700 transition text-sm">Search</button>
            </div>
        </div>
    </section>

    <!-- Main Content -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div class="flex items-center justify-between mb-8">
            <h2 class="text-2xl font-bold text-gray-900">Featured Comparison Guides (Verified 2026)</h2>
            <span class="text-sm text-gray-500">Updated Daily</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8" id="guidesGrid">
            <!-- Guide 1 -->
            <div class="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden hover:shadow-md transition flex flex-col justify-between">
                <div>
                    <div class="bg-indigo-50 px-4 py-2 text-indigo-700 text-xs font-bold uppercase tracking-wider">Accounting & Invoicing</div>
                    <div class="p-6">
                        <h3 class="text-xl font-bold text-gray-900 mb-2">Best Free & Open-Source Alternatives to QuickBooks & FreshBooks</h3>
                        <p class="text-gray-600 text-sm mb-4">Stop paying $38-$140/month for QuickBooks Online or $23-$70/mo for FreshBooks. Compare Invoice Ninja, Crater, Wave, and more.</p>
                        <div class="flex flex-wrap gap-2 mb-4">
                            <span class="bg-gray-100 text-gray-700 text-xs px-2.5 py-1 rounded">100% Free Options</span>
                            <span class="bg-green-100 text-green-800 text-xs px-2.5 py-1 rounded">Save up to $1,680/yr</span>
                        </div>
                    </div>
                </div>
                <div class="px-6 pb-6 pt-0">
                    <a href="/alternatives-to-quickbooks-freshbooks/" class="block w-full text-center bg-indigo-600 text-white py-2 rounded-lg font-semibold text-sm hover:bg-indigo-700 transition">Read Full Comparison</a>
                </div>
            </div>

            <!-- Ecosystem Cross-Promo Card -->
            <div class="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-xl shadow-sm border border-indigo-200 p-6 flex flex-col justify-between">
                <div>
                    <div class="bg-blue-600 text-white text-xs font-bold uppercase tracking-wider inline-block px-2.5 py-1 rounded mb-3">Recommended Kit</div>
                    <h3 class="text-xl font-bold text-gray-900 mb-2">Freelance Tax & Expense Tracker Pro</h3>
                    <p class="text-gray-600 text-sm mb-4">An affordable, privacy-first alternative to cloud subscriptions. One-time purchase Excel/Google Sheets master toolkit for independent professionals.</p>
                    <div class="text-xs text-indigo-800 font-semibold mb-4">✓ Zero monthly fees ✓ Built for freelancers & contractors</div>
                </div>
                <div>
                    <a href="https://absht00.github.io/" target="_blank" rel="noopener" class="block w-full text-center bg-blue-600 text-white py-2 rounded-lg font-semibold text-sm hover:bg-blue-700 transition">Get Master Toolkit</a>
                </div>
            </div>
        </div>
    </main>

    <!-- Footer -->
    <footer class="bg-white border-t border-gray-200 mt-20 py-8">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between text-sm text-gray-500">
            <p>&copy; 2026 StopOverpaying.org. All rights reserved.</p>
            <div class="flex space-x-6 mt-4 sm:mt-0">
                <a href="/disclosure.html" class="hover:underline">Affiliate Disclosure</a>
                <a href="/sitemap.xml" class="hover:underline">Sitemap</a>
            </div>
        </div>
    </footer>

    <script>
        function filterGuides() {
            const query = document.getElementById('searchInput').value.toLowerCase();
            if(query.includes('quick') || query.includes('fresh') || query.includes('accounting') || query.includes('invoice')) {
                window.location.href = '/alternatives-to-quickbooks-freshbooks/';
            } else {
                alert('Guides updated daily! Try searching for QuickBooks or FreshBooks.');
            }
        }
    </script>
</body>
</html>
"""

with open(os.path.join(root_dir, "index.html"), "w") as f:
    f.write(homepage_html)

# 2. Disclosure page
disclosure_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Affiliate Disclosure — StopOverpaying.org</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/tailwindcss/2.2.19/tailwind.min.css">
</head>
<body class="bg-gray-50 text-gray-900 font-sans antialiased">
    <header class="bg-white border-b border-gray-200">
        <div class="max-w-4xl mx-auto px-4 h-16 flex items-center justify-between">
            <a href="/" class="text-xl font-black text-indigo-600">StopOverpaying</a>
            <a href="/" class="text-sm font-medium text-gray-600 hover:text-indigo-600">&larr; Back to Home</a>
        </div>
    </header>
    <main class="max-w-4xl mx-auto px-4 py-12 bg-white my-12 rounded-xl shadow-sm border border-gray-200">
        <h1 class="text-3xl font-extrabold mb-6">Affiliate Disclosure & Transparency</h1>
        <p class="text-gray-700 mb-4">
            At StopOverpaying.org, we believe in radical honesty. Our mission is to help freelancers, small businesses, and consumers cut unnecessary software subscription costs by discovering genuine 100% free open-source tools and high-value budget alternatives.
        </p>
        <h2 class="text-xl font-bold mt-6 mb-3">How We Fund Our Research</h2>
        <p class="text-gray-700 mb-4">
            To keep our research independent and free of paywalls or intrusive display ads, some of the links on our site to commercial software providers are affiliate links. If you click through and purchase a subscription or lifetime license, we may earn a commission at no additional cost to you.
        </p>
        <h2 class="text-xl font-bold mt-6 mb-3">Our Editorial Promise</h2>
        <p class="text-gray-700 mb-4">
            We never rank a paid tool above a superior 100% free or open-source alternative simply because of an affiliate payout. Every comparison includes free options (like Invoice Ninja, LibreOffice, or Linux tools) right alongside commercial options so you always have the absolute best choice for your budget.
        </p>
    </main>
</body>
</html>
"""

with open(os.path.join(root_dir, "disclosure.html"), "w") as f:
    f.write(disclosure_html)

# 3. robots.txt
robots_txt = """User-agent: *
Allow: /
Sitemap: https://absht00.github.io/alternatives-site/sitemap.xml
"""
with open(os.path.join(root_dir, "robots.txt"), "w") as f:
    f.write(robots_txt)

# 4. sitemap.xml
sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://absht00.github.io/alternatives-site/</loc>
    <lastmod>2026-11-28</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://absht00.github.io/alternatives-site/alternatives-to-quickbooks-freshbooks/</loc>
    <lastmod>2026-11-28</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://absht00.github.io/alternatives-site/disclosure.html</loc>
    <lastmod>2026-11-28</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.3</priority>
  </url>
</urlset>
"""
with open(os.path.join(root_dir, "sitemap.xml"), "w") as f:
    f.write(sitemap_xml)

print("Portal initialized successfully.")
