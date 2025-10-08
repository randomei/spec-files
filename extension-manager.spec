%global app_id com.mattjakeman.ExtensionManager

Name:           extension-manager
Version:        0.6.5
Release:        1%{?dist}
Summary:        Extension manager for gnome

License:        GPL-3.0-only
URL:            https://github.com/mjakeman/extension-manager
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  blueprint-compiler
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

%description
A native tool for browsing, installing, and managing GNOME Shell Extensions.

%prep
%autosetup -n %{name}-%{version}

%build
%meson -Dbacktrace=false
%meson_build

%install
%meson_install
%find_lang %{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{app_id}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml

%files -f %{name}.lang
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_metainfodir}/%{app_id}.metainfo.xml
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/glib-2.0/schemas/%{app_id}.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-symbolic.svg

%changelog
* Fri Oct 3 2025 <mail@umutdemir.me> - 0.6.5-1
- Update to 0.6.5

* Wed Sep 17 2025 <mail@umutdemir.me> - 0.6.4-1
- Update to 0.6.4

* Thu Apr 3 2025 <mail@umutdemir.me> - 0.6.3-1
- Update to 0.6.3

* Wed Mar 19 2025 <mail@umutdemir.me> - 0.6.2-1
- Update to 0.6.2

* Fri Jan 10 2025 <mail@umutdemir.me> - 0.6.1-1
- Update to 0.6.1
- Add check

* Mon Dec 2 2024 <mail@umutdemir.me> - 0.6.0-1
- Update to 0.6.0
- Remove backtrace support
- Remove unneeded dependencies
