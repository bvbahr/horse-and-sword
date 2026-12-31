# horse-and-sword

A co-op campaign-map and real-time-battle game in a world of our own: a few friends share one campaign and fight its battles together, with thousands of soldiers on the field.
Strategic depth comes from content and mods rather than hard-coded features, so the base game is itself a mod stack that others can change or replace.
The look is blocky rigid-part art from our own pipeline, which keeps big battles cheap to draw.


## Building

1. Install the system packages in `toolchain/apt-packages.txt` (Linux), and [mise](https://mise.jdx.dev).
2. Choose where builds and caches go: nothing is written into the checkout. Set the folder once per host in your user mise config, `~/.config/mise/config.toml`:

   ```toml
   [env]
   HAS_BUILD = "/a/folder/for/horse-and-sword/builds"
   ```

   Every task stops and says so while it is unset.
3. From the checkout: `mise install`, then `mise run build`; `mise run hooks` makes git run the quick checks before each commit, and `mise run check` adds the tests. To bring a branch to main, merge main into it, so that the tests run on the merged code, then `mise run check` and `mise run land <branch>`. `mise run pack` makes the zip a player on the same system, Linux or Windows, unpacks and plays from. `mise tasks ls` lists the rest.
