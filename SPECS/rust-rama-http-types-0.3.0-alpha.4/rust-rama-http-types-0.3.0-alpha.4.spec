# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-http-types
%global full_version 0.3.0-alpha.4
%global pkgname rama-http-types-0.3.0-alpha.4

Name:           rust-rama-http-types-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-http-types"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:b6dae655a72da5f2b97cfacb67960d8b28c5025e62707b4c8c5f0c5c9843a444
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(ahash-0.8/default) >= 0.8.0
Requires:       crate(bytes-1/default) >= 1.0.0
Requires:       crate(const-format-0.2/default) >= 0.2.0
Requires:       crate(fnv-1/default) >= 1.0.0
Requires:       crate(http-1/default) >= 1.0.0
Requires:       crate(http-body-1/default) >= 1.0.0
Requires:       crate(http-body-util-0.1/default) >= 0.1.0
Requires:       crate(itoa-1/default) >= 1.0.0
Requires:       crate(memchr-2/default) >= 2.7.0
Requires:       crate(mime-0.3/default) >= 0.3.17
Requires:       crate(mime-guess-2) >= 2.0.0
Requires:       crate(nom-8/default) >= 8.0.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-core-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-error-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-macros-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rama-utils-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(rand-0.9/default) >= 0.9.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(serde-json-1/default) >= 1.0.0
Requires:       crate(sync-wrapper-1/default) >= 1.0.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/io-std) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-http-types"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
