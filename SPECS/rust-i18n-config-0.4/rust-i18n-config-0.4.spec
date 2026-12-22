# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name i18n-config
%global full_version 0.4.8
%global pkgname i18n-config-0.4

Name:           rust-i18n-config-0.4
Version:        0.4.8
Release:        %autorelease
Summary:        Rust crate "i18n-config"
License:        MIT
URL:            https://github.com/kellpossible/cargo-i18n/tree/master/i18n-config
#!RemoteAsset:  sha256:3e06b90c8a0d252e203c94344b21e35a30f3a3a85dc7db5af8f8df9f3e0c63ef
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(basic-toml-0.1/default) >= 0.1.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-derive-1/default) >= 1.0.0
Requires:       crate(thiserror-1/default) >= 1.0.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0
Requires:       crate(unic-langid-0.9/serde) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "i18n-config"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
