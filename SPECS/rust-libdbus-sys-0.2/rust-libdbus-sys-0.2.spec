# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name libdbus-sys
%global full_version 0.2.7
%global pkgname libdbus-sys-0.2

Name:           rust-libdbus-sys-0.2
Version:        0.2.7
Release:        %autorelease
Summary:        Rust crate "libdbus-sys"
License:        Apache-2.0 OR MIT
URL:            https://github.com/diwic/dbus-rs
#!RemoteAsset:  sha256:328c4789d42200f1eeec05bd86c9c13c7f091d2ba9a6ea35acdf51f31bc0f043
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "libdbus-sys"

%package     -n %{name}+cc
Summary:        FFI bindings to libdbus - feature "cc" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cc-1/default) >= 1.0.78
Provides:       crate(%{pkgname}/cc) = %{version}
Provides:       crate(%{pkgname}/vendored) = %{version}

%description -n %{name}+cc
This metapackage enables feature "cc" for the Rust libdbus-sys crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "vendored" feature.

%package     -n %{name}+pkg-config
Summary:        FFI bindings to libdbus - feature "pkg-config" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(pkg-config-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/pkg-config) = %{version}

%description -n %{name}+pkg-config
This metapackage enables feature "pkg-config" for the Rust libdbus-sys crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
