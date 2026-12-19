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
  <p>AetherBlend started as an IK rig generator and has grown into a toolkit for working with FFXIV in Blender, for both game modding and creative work.</p>
</section>

<section>
  <h2>A rig built around your character</h2>
  <p>AetherBlend adapts Rigify to FFXIV's armature and generates a metarig fitted to your character's proportions and C+. The original game bones are linked to the control rig rather than replaced, so poses and animations stay compatible with the game.</p>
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
      <p>Game compatibility is central to AetherBlend, including pose export for GPose and animation export for modding.</p>
      <p class="muted">The goal is to keep poses and motion consistent between Blender and FFXIV.</p>
    </div>
  </div>
</section>

<section>
  <h2>Road to 1.0</h2>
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
        <p>Consider starring the repository on GitHub. It helps others discover the project and makes it easy to find again.</p>
      </div>
      <a class="btn" href="{{ab_github}}">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m12 3 2.8 5.7 6.3.9-4.5 4.4 1.1 6.2-5.7-3-5.7 3 1.1-6.2-4.5-4.4 6.3-.9Z"/></svg>
        Star on GitHub
      </a>
    </div>
</section>

</div>
