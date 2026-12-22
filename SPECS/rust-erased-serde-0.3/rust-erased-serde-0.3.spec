# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name erased-serde
%global full_version 0.3.31
%global pkgname erased-serde-0.3

Name:           rust-erased-serde-0.3
Version:        0.3.31
Release:        %autorelease
Summary:        Rust crate "erased-serde"
License:        MIT OR Apache-2.0
URL:            https://github.com/dtolnay/erased-serde
#!RemoteAsset:  sha256:6c138974f9d5e7fe373eb04df7cae98833802ae4b11c24ac7039a21d5af4b26c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(serde-1) >= 1.0.166

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/unstable-debug) = %{version}

%description
Source code for takopackized Rust crate "erased-serde"

%package     -n %{name}+alloc
Summary:        Type-erased Serialize and Serializer traits - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/alloc) >= 1.0.166
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust erased-serde crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Type-erased Serialize and Serializer traits - feature "std" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/std) >= 1.0.166
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust erased-serde crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
