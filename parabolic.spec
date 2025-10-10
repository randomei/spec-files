Name:           parabolic
Version:        2025.10.2
Release:        1%{?dist}
Summary:        Download web video and audio

License:        GPL-3.0
URL:            https://github.com/NickvisionApps/Parabolic
Source0:        %{url}/archive/refs/heads/main.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  boost-devel
BuildRequires:  libxml++-devel
BuildRequires:  blueprint-compiler
BuildRequires:  vcpkg
BuildRequires:  git
BuildRequires:  perl
BuildRequires:  bison
BuildRequires:  sqlcipher
BuildRequires:  glib2
BuildRequires:  libsecret
BuildRequires:  perl-FindBin
BuildRequires:  perl-IPC-Cmd
BuildRequires:  perl-File-Compare
BuildRequires:  perl-File-Copy
BuildRequires:  perl-Time-Piece
BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  sqlcipher-devel
BuildRequires:  gtk4-devel
BuildRequires:  libadwaita-devel

%description
Download web video and audio.
 • A powerful yt-dlp frontend
 • Supports downloading videos in multiple formats (mp4, webm, mp3, opus, flac, and wav)
 • Run multiple downloads at a time
 • Supports downloading metadata and video subtitles

%prep
%autosetup -n Parabolic-main

export VCPKG_ROOT=%{_builddir}/vcpkg
export VCPKG_DEFAULT_TRIPLET=x64-linux

if [ ! -d "$VCPKG_ROOT" ]; then
    git clone https://github.com/microsoft/vcpkg.git $VCPKG_ROOT
    pushd $VCPKG_ROOT
    ./bootstrap-vcpkg.sh
    popd
fi

$VCPKG_ROOT/vcpkg install libnick libxmlpp boost-date-time

%build
export VCPKG_ROOT=%{_builddir}/vcpkg
export VCPKG_DEFAULT_TRIPLET=x64-linux
mkdir -p build
cd build
cmake .. -DCMAKE_BUILD_TYPE=Release -DCMAKE_TOOLCHAIN_FILE=$VCPKG_ROOT/scripts/buildsystems/vcpkg.cmake
cmake --build .

%install
mkdir -p %{buildroot}%{_bindir}
cp -r build/org.nickvision.tubeconverter.gnome/* %{buildroot}%{_bindir}/

%files
%{_bindir}/*

%changelog
* Sun Oct 05 2025 Nick Logozzo <nlogozzo225@gmail.com> - 2025.10.2-1
- Added support for the nsig decryption yt-dlp plugin
- Added support for the srt_fix yt-dlp plugin
- Added the ability to see exact yt-dlp error during validation
- Fixed an issue where incompatible OPUS audios would be selected on Windows
- Fixed an issue where no formats were available when preferred codecs were set

