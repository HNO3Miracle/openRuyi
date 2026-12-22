# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name whoami
%global full_version 1.6.1
%global pkgname whoami-1

Name:           rust-whoami-1
Version:        1.6.1
Release:        %autorelease
Summary:        Rust crate "whoami"
License:        Apache-2.0 OR BSL-1.0 OR MIT
URL:            https://github.com/ardaku/whoami/blob/v1/CHANGELOG.md
#!RemoteAsset:  sha256:5d4a4db5077702ca3015d3d02d74974948aba2ad9e12ab7df718ee64ccd7e97d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# wasite is only used on WASI and is not packaged.
Patch2000:      2000-Cargo.toml-drop-the-WASI-only-wasite-dependency.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(libredox-0.1/default) >= 0.1.1

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "whoami"

%package     -n %{name}+web-sys
Summary:        Retrieve the current user and environment - feature "web-sys" and 2 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-sys-0.3/default) >= 0.3.0
Requires:       crate(web-sys-0.3/document) >= 0.3.0
Requires:       crate(web-sys-0.3/location) >= 0.3.0
Requires:       crate(web-sys-0.3/navigator) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/web) = %{version}
Provides:       crate(%{pkgname}/web-sys) = %{version}

%description -n %{name}+web-sys
This metapackage enables feature "web-sys" for the Rust whoami crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default", and "web" features.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
