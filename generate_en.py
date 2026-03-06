#!/usr/bin/env python3
"""Generate PPT slides for AI Interview"""
from pathlib import Path

BASE = '''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=1280, initial-scale=1.0"/>
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4.1.13/dist/index.global.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>body{{font-family:'Inter',sans-serif;background:#0f172a}}</style>
</head>
<body class="min-h-screen flex items-center justify-center p-8">{content}</body></html>'''

slides = [
("slide_01.html", "AI Bubble or Revolution?", '''
<div class="slide w-[1280px] h-[720px] bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 rounded-2xl shadow-2xl flex flex-col items-center justify-center text-white p-16 relative overflow-hidden">
<div class="absolute inset-0 opacity-20" style="background-image:radial-gradient(circle at 2px 2px,white 1px,transparent 0);background-size:40px 40px"></div>
<div class="z-10 text-center">
<p class="text-purple-300 text-lg mb-4 tracking-widest uppercase">AI Industry Analysis</p>
<h1 class="text-7xl font-bold mb-6 leading-tight">AI Bubble or Revolution?</h1>
<p class="text-2xl text-slate-300 mb-12 max-w-3xl">Anthropic CEO Dario Amodei on the Future of Artificial Intelligence</p>
<div class="flex items-center justify-center gap-8 text-sm text-slate-400">
<span>📅 2026-03-06</span><span>•</span><span>🎬 YouTube Interview</span>
</div></div></div>'''),

("slide_02.html", "Contents", '''
<div class="slide w-[1280px] h-[720px] bg-slate-900 rounded-2xl shadow-2xl flex p-16 text-white">
<div class="w-1/3 flex flex-col justify-center border-r border-slate-700 pr-12">
<h2 class="text-5xl font-bold mb-4">Contents</h2><p class="text-slate-400">Overview</p>
</div>
<div class="w-2/3 flex flex-col justify-center pl-12 space-y-6">
<div class="flex items-center gap-6"><span class="w-14 h-14 rounded-full bg-purple-600 flex items-center justify-center text-xl font-bold">01</span><div><h3 class="text-xl font-semibold">AI Bubble Debate</h3><p class="text-slate-400 text-sm">Are we in a bubble?</p></div></div>
<div class="flex items-center gap-6"><span class="w-14 h-14 rounded-full bg-blue-600 flex items-center justify-center text-xl font-bold">02</span><div><h3 class="text-xl font-semibold">Technology vs Economics</h3><p class="text-slate-400 text-sm">The core tension</p></div></div>
<div class="flex items-center gap-6"><span class="w-14 h-14 rounded-full bg-emerald-600 flex items-center justify-center text-xl font-bold">03</span><div><h3 class="text-xl font-semibold">Cone of Uncertainty</h3><p class="text-slate-400 text-sm">Planning amid uncertainty</p></div></div>
<div class="flex items-center gap-6"><span class="w-14 h-14 rounded-full bg-amber-600 flex items-center justify-center text-xl font-bold">04</span><div><h3 class="text-xl font-semibold">Chip Investment</h3><p class="text-slate-400 text-sm">The $50B decision</p></div></div>
<div class="flex items-center gap-6"><span class="w-14 h-14 rounded-full bg-rose-600 flex items-center justify-center text-xl font-bold">05</span><div><h3 class="text-xl font-semibold">Competition Landscape</h3><p class="text-slate-400 text-sm">Google vs OpenAI vs Anthropic</p></div></div>
</div></div>'''),

("slide_03.html", "AI Bubble - The Core Question", '''
<div class="slide w-[1280px] h-[720px] bg-slate-900 rounded-2xl shadow-2xl p-16 text-white flex flex-col">
<div class="mb-8"><p class="text-purple-400 font-semibold mb-2">THE CORE QUESTION</p><h2 class="text-4xl font-bold">Are We in an AI Bubble?</h2></div>
<div class="flex-1 grid grid-cols-2 gap-8">
<div class="bg-gradient-to-br from-purple-900/50 to-slate-800 rounded-xl p-8 flex flex-col justify-center">
<div class="text-6xl mb-4">💰</div><h3 class="text-2xl font-bold mb-4">Economic Muscle</h3><p class="text-slate-300">AI industry represents <strong class="text-purple-400">potentially all US GDP growth</strong>, absorbing massive capital investment</p>
</div>
<div class="space-y-4">
<div class="bg-slate-800 rounded-xl p-6 border-l-4 border-purple-500"><h4 class="font-bold mb-2">The Question</h4><p class="text-slate-300">With such massive investment, is this sustainable?</p></div>
<div class="bg-slate-800 rounded-xl p-6 border-l-4 border-blue-500"><h4 class="font-bold mb-2">Dario's View</h4><p class="text-slate-300">Technology is solid, but economic timing is uncertain</p></div>
<div class="bg-gradient-to-r from-purple-600 to-blue-600 rounded-xl p-6"><p class="font-semibold">💡 The bubble question separates technology from economics</p></div>
</div>
</div></div>'''),

("slide_04.html", "Technology Side - Bullish", '''
<div class="slide w-[1280px] h-[720px] bg-slate-900 rounded-2xl shadow-2xl p-16 text-white flex flex-col">
<div class="mb-8"><p class="text-emerald-400 font-semibold mb-2">TECHNOLOGY SIDE</p><h2 class="text-4xl font-bold">Why Dario is Technologically Bullish</h2></div>
<div class="flex-1 grid grid-cols-3 gap-6">
<div class="bg-slate-800 rounded-xl p-6 flex flex-col"><div class="text-4xl mb-4">📈</div><h3 class="text-xl font-bold mb-3">Scaling Laws</h3><p class="text-slate-300 flex-1">More compute + more data = better AI. First documented by Anthropic team.</p></div>
<div class="bg-slate-800 rounded-xl p-6 flex flex-col"><div class="text-4xl mb-4">🎯</div><h3 class="text-xl font-bold mb-3">Universal Improvement</h3><p class="text-slate-300 flex-1">Better at coding, science, medicine, law, finance - all sources of economic value.</p></div>
<div class="bg-gradient-to-br from-emerald-600 to-teal-600 rounded-xl p-6 flex flex-col"><div class="text-4xl mb-4">🚀</div><h3 class="text-xl font-bold mb-3">10x Growth</h3><p class="text-white/90 flex-1">Anthropic revenue: <strong>10x per year</strong> for 3 consecutive years</p></div>
</div>
<div class="mt-6 bg-emerald-900/30 rounded-xl p-6 border border-emerald-600/30"><p class="text-emerald-300 font-semibold">✅ Technology pencils out, but economic timing remains uncertain</p></div></div>'''),

("slide_05.html", "The Cone of Uncertainty", '''
<div class="slide w-[1280px] h-[720px] bg-slate-900 rounded-2xl shadow-2xl p-16 text-white flex flex-col">
<div class="mb-8"><p class="text-amber-400 font-semibold mb-2">UNCERTAINTY</p><h2 class="text-4xl font-bold">The Cone of Uncertainty</h2></div>
<div class="flex-1 flex gap-8">
<div class="w-1/2 bg-slate-800 rounded-xl p-8 flex flex-col justify-center">
<h3 class="text-xl font-bold mb-6">Revenue Projection Range</h3>
<div class="space-y-4">
<div class="flex items-center gap-4"><div class="w-32 text-right text-slate-400">Conservative</div><div class="flex-1 bg-slate-700 rounded-full h-8"><div class="bg-emerald-500 h-8 rounded-full flex items-center justify-end pr-3" style="width:30%"><span class="font-bold">$20B</span></div></div></div>
<div class="flex items-center gap-4"><div class="w-32 text-right text-slate-400">Base Case</div><div class="flex-1 bg-slate-700 rounded-full h-8"><div class="bg-blue-500 h-8 rounded-full flex items-center justify-end pr-3" style="width:60%"><span class="font-bold">$50B</span></div></div></div>
<div class="flex items-center gap-4"><div class="w-32 text-right text-slate-400">Optimistic</div><div class="flex-1 bg-slate-700 rounded-full h-8"><div class="bg-purple-500 h-8 rounded-full flex items-center justify-end pr-3" style="width:100%"><span class="font-bold">$100B+</span></div></div></div>
</div>
</div>
<div class="w-1/2 space-y-4">
<div class="bg-slate-800 rounded-xl p-6"><h4 class="font-bold mb-2 text-amber-400">Wide Range</h4><p class="text-slate-300">"I don't know if a year from now it's going to be $20B or $50B or $100B+"</p></div>
<div class="bg-slate-800 rounded-xl p-6"><h4 class="font-bold mb-2 text-emerald-400">Conservative Strategy</h4><p class="text-slate-300">"I try to plan in a conservative way so I plan for the lower side"</p></div>
</div>
</div></div>'''),

("slide_06.html", "$50 Billion Decision", '''
<div class="slide w-[1280px] h-[720px] bg-slate-900 rounded-2xl shadow-2xl p-16 text-white flex flex-col">
<div class="mb-8"><p class="text-rose-400 font-semibold mb-2">CAPITAL REQUIREMENTS</p><h2 class="text-4xl font-bold">The $50 Billion Data Center Decision</h2></div>
<div class="flex-1 flex gap-8">
<div class="w-1/3 bg-gradient-to-br from-rose-600 to-orange-600 rounded-xl p-8 text-white flex flex-col justify-center items-center">
<p class="text-7xl font-bold mb-4">$50B</p><p class="text-xl opacity-90">1 Gigawatt Data Center</p><p class="text-sm opacity-70 mt-4">5-year lifetime</p>
</div>
<div class="w-2/3 space-y-4">
<div class="flex items-center gap-4 bg-slate-800 rounded-xl p-5"><span class="w-12 h-12 rounded-full bg-rose-100 text-rose-600 flex items-center justify-center text-xl font-bold">1</span><div><h4 class="font-bold">Timeline Challenge</h4><p class="text-slate-400">1-2 years to build, must decide NOW for 2027 needs</p></div></div>
<div class="flex items-center gap-4 bg-slate-800 rounded-xl p-5"><span class="w-12 h-12 rounded-full bg-orange-100 text-orange-600 flex items-center justify-center text-xl font-bold">2</span><div><h4 class="font-bold">Under-investment Risk</h4><p class="text-slate-400">Not enough compute = turn customers away to competitors</p></div></div>
<div class="flex items-center gap-4 bg-slate-800 rounded-xl p-5"><span class="w-12 h-12 rounded-full bg-red-100 text-red-600 flex items-center justify-center text-xl font-bold">3</span><div><h4 class="font-bold">Over-investment Risk</h4><p class="text-slate-400">Too much compute = bankruptcy risk if revenue doesn't materialize</p></div></div>
</div>
</div></div>'''),

("slide_15.html", "Thank You", '''
<div class="slide w-[1280px] h-[720px] bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 rounded-2xl shadow-2xl flex flex-col items-center justify-center text-white p-16 relative overflow-hidden">
<div class="absolute inset-0 opacity-20" style="background-image:radial-gradient(circle at 2px 2px,white 1px,transparent 0);background-size:40px 40px"></div>
<div class="z-10 text-center">
<h1 class="text-7xl font-bold mb-6">Thank You</h1>
<p class="text-2xl text-slate-300 mb-8 max-w-3xl">The AI revolution is real, but the economic path remains uncertain</p>
<div class="bg-white/10 rounded-xl p-6 mb-8"><p class="text-lg text-slate-200">Key Takeaway: Technology pencils out, but timing is everything</p></div>
<div class="flex items-center justify-center gap-8 text-sm text-slate-400">
<span>🎬 Interview with Dario Amodei, CEO of Anthropic</span><span>•</span><span>📅 2026-03-06</span>
</div></div></div>'''),
]

out_dir = Path.home() / '.openclaw/workspace/ppt-output/video7/en'
out_dir.mkdir(parents=True, exist_ok=True)

for fname, title, content in slides:
    html = BASE.format(title=title, content=content)
    with open(out_dir / fname, 'w') as f:
        f.write(html)
    print(f"✅ {fname}")

print(f"\n🎉 Generated {len(slides)} slides in {out_dir}")
