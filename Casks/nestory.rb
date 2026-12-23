cask "nestory" do
  version "0.2.0-beta.2"
  sha256 "24c5d1abfc8184c06b681f045d9c068e0aafd7b19864c1c454dfe307a15d0446"

  url "https://github.com/rhenium2006-collab/Nestory/releases/download/v#{version}/Nestory-arm64.dmg"
  name "Nestory"
  desc "Private file and message sharing between Mac and browser"
  homepage "https://github.com/rhenium2006-collab/Nestory"

  depends_on arch: :arm64
  depends_on macos: ">= :sonoma"

  app "Nestory.app"
end
