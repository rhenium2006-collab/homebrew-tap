# Homebrew Tap

[Nestory](https://github.com/rhenium2006-collab/Nestory) shares files and messages between a Mac and a browser. Requires Apple silicon and macOS 14 or later.

## Install

```sh
brew install --cask rhenium2006-collab/tap/nestory
```

The current beta is ad hoc signed and has not been notarized by Apple.

## Upgrade

```sh
brew update
brew upgrade --cask nestory
```

## Uninstall

```sh
brew uninstall --cask nestory
```

Uninstalling keeps your data in `~/Library/Application Support/Nestory/`.

## Update the cask

After publishing the DMG, run the following command with the new release tag.

```sh
python3 scripts/update-nestory.py v0.2.0-beta.2
```

Review the version and SHA-256 in `Casks/nestory.rb` before committing.

## Vinora

[Vinora](https://github.com/rhenium2006-collab/Vinora) plays local and online music on Apple silicon Macs running macOS 12 or later. Version 1.0.0 requires Xcode Command Line Tools and is not notarized.

Once the cask is published, install, upgrade, or uninstall with the corresponding command.

```sh
brew install --cask rhenium2006-collab/tap/vinora
brew update
brew upgrade --cask vinora
brew uninstall --cask vinora
```

Uninstalling keeps your library and settings.

Maintainers can refresh the local cask after publishing a DMG. Replace the example tag with the published version.

```sh
python3 scripts/update-vinora.py v1.0.0
```
