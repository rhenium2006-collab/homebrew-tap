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
