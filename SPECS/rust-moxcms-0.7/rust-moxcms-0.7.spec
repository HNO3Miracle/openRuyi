# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name moxcms
%global full_version 0.7.11
%global pkgname moxcms-0.7

Name:           rust-moxcms-0.7
Version:        0.7.11
Release:        %autorelease
Summary:        Rust crate "moxcms"
License:        BSD-3-Clause OR Apache-2.0
URL:            https://github.com/awxkee/moxcms
#!RemoteAsset:  sha256:ac9557c559cd6fc9867e122e20d2cbefc9ca29d80d027a8e39310920ed2f0a97
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(num-traits-0.2/default) >= 0.2.0
Requires:       crate(pxfm-0.1/default) >= 0.1.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/avx) = %{version}
Provides:       crate(%{pkgname}/avx512) = %{version}
Provides:       crate(%{pkgname}/neon) = %{version}
Provides:       crate(%{pkgname}/options) = %{version}
Provides:       crate(%{pkgname}/sse) = %{version}

%description
Source code for takopackized Rust crate "moxcms"

%package     -n %{name}+default
Summary:        Simple Color Management in Rust - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/avx) = %{version}
Requires:       crate(%{pkgname}/neon) = %{version}
Requires:       crate(%{pkgname}/sse) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust moxcms crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
