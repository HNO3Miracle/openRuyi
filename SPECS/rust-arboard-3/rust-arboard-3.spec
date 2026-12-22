# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name arboard
%global full_version 3.7.0
%global pkgname arboard-3

Name:           rust-arboard-3
Version:        3.7.0
Release:        %autorelease
Summary:        Rust crate "arboard"
License:        MIT OR Apache-2.0
URL:            https://github.com/1Password/arboard
#!RemoteAsset:  sha256:aeb9553e62312c8756a5979254fc6d7da8bbeb5986a1e17037fab932f7037917
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# objc2-app-kit is only used on macOS and is not packaged.
Patch2000:      2000-Cargo.toml-drop-the-macOS-only-objc2-app-kit-depende.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(clipboard-win-5/default) >= 5.3.1
Requires:       crate(clipboard-win-5/std) >= 5.3.1
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(objc2-0.6/default) >= 0.6.0
Requires:       crate(objc2-foundation-0.3/nsarray) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsenumerator) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsgeometry) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsstring) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsvalue) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/std) >= 0.3.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(percent-encoding-2/default) >= 2.3.1
Requires:       crate(windows-sys-0.52/default) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-foundation) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-storage-filesystem) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-dataexchange) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-memory) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-ole) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-ui-shell) >= 0.52.0
Requires:       crate(x11rb-0.13/default) >= 0.13.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "arboard"

%package     -n %{name}+core-graphics
Summary:        Image and text handling for the OS clipboard - feature "core-graphics"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(objc2-core-graphics-0.3/cgcolorspace) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/cgdataprovider) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/cgimage) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/std) >= 0.3.0
Provides:       crate(%{pkgname}/core-graphics) = %{version}

%description -n %{name}+core-graphics
This metapackage enables feature "core-graphics" for the Rust arboard crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+image
Summary:        Image and text handling for the OS clipboard - feature "image"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(image-0.25/bmp) >= 0.25.0
Requires:       crate(image-0.25/png) >= 0.25.0
Requires:       crate(image-0.25/tiff) >= 0.25.0
Provides:       crate(%{pkgname}/image) = %{version}

%description -n %{name}+image
This metapackage enables feature "image" for the Rust arboard crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+image-data
Summary:        Image and text handling for the OS clipboard - feature "image-data" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/core-graphics) = %{version}
Requires:       crate(%{pkgname}/image) = %{version}
Requires:       crate(%{pkgname}/windows-sys) = %{version}
Requires:       crate(objc2-core-foundation-0.3/cfcgtypes) >= 0.3.0
Requires:       crate(objc2-core-foundation-0.3/std) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/cgcolorspace) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/cgdataprovider) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/cgimage) >= 0.3.0
Requires:       crate(objc2-core-graphics-0.3/std) >= 0.3.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/image-data) = %{version}

%description -n %{name}+image-data
This metapackage enables feature "image-data" for the Rust arboard crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%package     -n %{name}+windows-sys
Summary:        Image and text handling for the OS clipboard - feature "windows-sys"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(windows-sys-0.52/win32-foundation) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-graphics-gdi) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-storage-filesystem) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-dataexchange) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-memory) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-system-ole) >= 0.52.0
Requires:       crate(windows-sys-0.52/win32-ui-shell) >= 0.52.0
Provides:       crate(%{pkgname}/windows-sys) = %{version}

%description -n %{name}+windows-sys
This metapackage enables feature "windows-sys" for the Rust arboard crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wl-clipboard-rs
Summary:        Image and text handling for the OS clipboard - feature "wl-clipboard-rs" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wl-clipboard-rs-0.9/default) >= 0.9.3
Provides:       crate(%{pkgname}/wayland-data-control) = %{version}
Provides:       crate(%{pkgname}/wl-clipboard-rs) = %{version}

%description -n %{name}+wl-clipboard-rs
This metapackage enables feature "wl-clipboard-rs" for the Rust arboard crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "wayland-data-control" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
