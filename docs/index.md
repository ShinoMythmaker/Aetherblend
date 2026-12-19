---
layout: home
title: AetherBlend
titleTemplate: FFXIV modding and creative work in Blender
---

<div class="vp-doc container home">

<section class="hero">
  <img class="logo" src="/img/logo.png" alt="AetherBlend">
  <p class="badge">Blender {{blender_min}}+ · v{{ab_version}} · Beta</p>
  <p class="lead">AetherBlend is a toolkit for FFXIV modding and creative work in Blender, built with game compatibility in mind.</p>
  <p class="note">Currently in beta; tools and workflows are still being refined.</p>
  <div class="btn-row">
    <a class="drop-link large" href="{{latest_release_repo}}" draggable="true" title="Drag this button into a Blender window to install">Drag into Blender</a>
    <a class="btn" href="/guides/installation">Installation guide</a>
    <a class="btn" href="{{ab_github}}">View on GitHub</a>
  </div>
</section>

<div class="showcase"><img src="/img/showcase.jpg" alt="AetherBlend showcase"></div>

<section>
  <h2>About AetherBlend</h2>
  <p>AetherBlend started as an IK rig generator and has grown into a broader toolkit for working with FFXIV in Blender. It supports both game modding and creative work in Blender, making it fast and easy to get your work done.</p>
  <p class="muted">The addon is still in beta and we are still actively working on bringing all features to a healthy and polished state.</p>
</section>

<section>
  <h2>A rig built around your character</h2>
  <p>AetherBlend adapts Rigify to FFXIV's armature, adding controls and generating a metarig fitted to your character's proportions and C+.</p>
  <p>The original game bones are linked to the control rig rather than replaced, preserving game compatibility while giving you Blender controls for posing and animation.</p>
  <div class="rig-demos">
    <figure class="demo-card">
      <figcaption>IK controls</figcaption>
      <img src="/img/ik_demo.gif" loading="lazy" alt="IK controls demonstration">
    </figure>
    <figure class="demo-card">
      <figcaption>Heel controls</figcaption>
      <img src="/img/heels_demo.gif" loading="lazy" alt="Heel controls demonstration">
    </figure>
    <figure class="demo-card">
      <figcaption>Spline controls</figcaption>
      <img src="/img/spline_demo.gif" loading="lazy" alt="Spline controls demonstration">
    </figure>
  </div>
  <div class="compatibility">
    <img src="/img/gpose_demo.gif" loading="lazy" alt="GPose export with thumbnail support demonstration">
    <div>
      <h3>Blender-FFXIV backwards compatible</h3>
      <p>AetherBlend can be used for GPose and animation export for modding.</p>
      <p>The goal is to keep poses and motion consistent between Blender and FFXIV.</p>
    </div>
  </div>
</section>

<section>
  <h2>Road to 1.0</h2>
  <p>These are the features planned for 1.0, nothing is set in stone and we are still working on making everything smooth.</p>
  <div class="roadmap">
    <div class="roadmap-card available">
      <span class="status-label">Available in beta</span>
      <h3>What you can use today</h3>
      <ul>
        <li>Character import</li>
        <li>C+ application</li>
        <li>Full rig generation</li>
        <li>GPose export</li>
        <li>Animation export</li>
        <li>VFX toolkits</li>
      </ul>
    </div>
    <div class="roadmap-card planned">
      <span class="status-label">Still to come</span>
      <h3>Planned for 1.0</h3>
      <ul>
        <li>Animation and GPose import</li>
        <li>Action Library</li>
        <li>C+ export</li>
        <li>AetherBridge <small>Seamless actor streaming between FFXIV and Blender</small></li>
      </ul>
    </div>
  </div>
</section>

<section>
  <h2>Support &amp; Feedback</h2>
  <div class="cards support">
    <a class="card" href="https://discord.gg/NEF7TdXGqH"><span class="ico ico-chat"></span><h3>Join the Discord</h3>
      <p>Ask questions, share your work and follow development.</p></a>
    <a class="card" href="{{ab_github}}/issues"><span class="ico ico-bug"></span><h3>Report a bug</h3>
      <p>Found something broken? Open an issue on GitHub.</p></a>
    <a class="card" href="{{ab_github}}/issues"><span class="ico ico-idea"></span><h3>Suggest a feature</h3>
      <p>Tell us what would make AetherBlend better for you.</p></a>
  </div>
</section>

<section>
  <h2>Acknowledgements</h2>
  <div class="thanks">
    <p class="featured">A special thank you to <a href="https://github.com/ExplosiveOats">Oats</a>, co-developer, for the care and dedication she brings to AetherBlend and its community. I'm deeply grateful she joined the team and that we get to build this project together.</p>
    <ul>
      <li><a href="https://github.com/PassiveModding">PassiveModding</a>, creator of <a href="https://github.com/PassiveModding/Meddle">Meddle</a> and <a href="{{meddle_github}}">Meddle Tools</a>, for tools that helped inspire AetherBlend.</li>
      <li><a href="https://github.com/kajupe">Kaj</a>, creator of <a href="https://github.com/kajupe/FFGear">FFGear</a>, for letting us implement it into AetherBlend aswell as consulting.</li>
      <li><a href="https://github.com/sleepybnuuy">sleepybunny</a>, whose <a href="https://github.com/sleepybnuuy/bustomize">bustomize</a> provided the foundation for AetherBlend's C+ application.</li>
      <li>The AetherBlend, <a href="https://github.com/MekuMaki/Mektools">Mektools</a> and <a href="https://github.com/ShinoMythmaker/Myth-Tools">Mythtools</a> communities, and our Patreon supporters, for their continued support.</li>
    </ul>
  </div>
</section>

<section>
  <div class="star-callout">
      <div>
        <h3>Finding AetherBlend useful?</h3>
        <p>If AetherBlend is useful to you, consider supporting us. A Star on github helps others discover the project.</p>
      </div>
      <div class="btn-group">
        <a class="btn" href="{{ab_github}}">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m12 3 2.8 5.7 6.3.9-4.5 4.4 1.1 6.2-5.7-3-5.7 3 1.1-6.2-4.5-4.4 6.3-.9Z"/></svg>
          Star on GitHub
        </a>
        <a class="btn" href="https://ko-fi.com/mythmakerstudio">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="#FF5E5B" aria-hidden="true" focusable="false"><path d="M11.351 2.715c-2.7 0-4.986.025-6.83.26C2.078 3.285 0 5.154 0 8.61c0 3.506.182 6.13 1.585 8.493 1.584 2.701 4.233 4.182 7.662 4.182h.83c4.209 0 6.494-2.234 7.637-4a9.5 9.5 0 0 0 1.091-2.338C21.792 14.688 24 12.22 24 9.208v-.415c0-3.247-2.13-5.507-5.792-5.87-1.558-.156-2.65-.208-6.857-.208m0 1.947c4.208 0 5.09.052 6.571.182 2.624.311 4.13 1.584 4.13 4v.39c0 2.156-1.792 3.844-3.87 3.844h-.935l-.156.649c-.208 1.013-.597 1.818-1.039 2.546-.909 1.428-2.545 3.064-5.922 3.064h-.805c-2.571 0-4.831-.883-6.078-3.195-1.09-2-1.298-4.155-1.298-7.506 0-2.181.857-3.402 3.012-3.714 1.533-.233 3.559-.26 6.39-.26m6.547 2.287c-.416 0-.65.234-.65.546v2.935c0 .311.234.545.65.545 1.324 0 2.051-.754 2.051-2s-.727-2.026-2.052-2.026m-10.39.182c-1.818 0-3.013 1.48-3.013 3.142 0 1.533.858 2.857 1.949 3.897.727.701 1.87 1.429 2.649 1.896a1.47 1.47 0 0 0 1.507 0c.78-.467 1.922-1.195 2.623-1.896 1.117-1.039 1.974-2.364 1.974-3.897 0-1.662-1.247-3.142-3.039-3.142-1.065 0-1.792.545-2.338 1.298-.493-.753-1.246-1.298-2.312-1.298"/></svg>
          Ko-fi
        </a>
        <a class="btn" href="https://www.patreon.com/ShinoMythmaker">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="#FF424D" aria-hidden="true" focusable="false"><path d="M22.957 7.21c-.004-3.064-2.391-5.576-5.191-6.482-3.478-1.125-8.064-.962-11.384.604C2.357 3.231 1.093 7.391 1.046 11.54c-.039 3.411.302 12.396 5.369 12.46 3.765.047 4.326-4.804 6.068-7.141 1.24-1.662 2.836-2.132 4.801-2.618 3.376-.836 5.678-3.501 5.673-7.031Z"/></svg>
          Patreon
        </a>
      </div>
    </div>
</section>

</div>
