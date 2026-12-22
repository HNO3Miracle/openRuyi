# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-utils
%global full_version 0.3.0-alpha.4
%global pkgname rama-utils-0.3.0-alpha.4

Name:           rust-rama-utils-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-utils"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:bf28b18ba4a57f8334d7992d3f8020194ea359b246ae6f8f98b8df524c7a14ef
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(const-format-0.2/default) >= 0.2.0
Requires:       crate(parking-lot-0.12/default) >= 0.12.0
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.0
Requires:       crate(rama-macros-0.3.0-alpha.4/default) >= 0.3.0-alpha.4
Requires:       crate(regex-1/default) >= 1.12.0
Requires:       crate(serde-1/default) >= 1.0.0
Requires:       crate(serde-1/derive) >= 1.0.0
Requires:       crate(smallvec-1/const-generics) >= 1.15.0
Requires:       crate(smallvec-1/const-new) >= 1.15.0
Requires:       crate(smallvec-1/default) >= 1.15.0
Requires:       crate(smallvec-1/serde) >= 1.15.0
Requires:       crate(smallvec-1/write) >= 1.15.0
Requires:       crate(smol-str-0.3/default) >= 0.3.0
Requires:       crate(tokio-1/default) >= 1.48.0
Requires:       crate(tokio-1/macros) >= 1.48.0
Requires:       crate(tokio-1/time) >= 1.48.0
Requires:       crate(wildcard-0.3/default) >= 0.3.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-utils"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
