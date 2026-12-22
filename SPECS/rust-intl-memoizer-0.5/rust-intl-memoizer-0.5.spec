# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name intl-memoizer
%global full_version 0.5.3
%global pkgname intl-memoizer-0.5

Name:           rust-intl-memoizer-0.5
Version:        0.5.3
Release:        %autorelease
Summary:        Rust crate "intl-memoizer"
License:        Apache-2.0 OR MIT
URL:            https://www.projectfluent.org
#!RemoteAsset:  sha256:310da2e345f5eb861e7a07ee182262e94975051db9e4223e909ba90f392f163f
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(type-map-0.5/default) >= 0.5.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "intl-memoizer"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
