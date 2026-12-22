# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name rama-macros
%global full_version 0.3.0-alpha.4
%global pkgname rama-macros-0.3.0-alpha.4

Name:           rust-rama-macros-0.3.0-alpha.4
Version:        0.3.0
Release:        %autorelease
Summary:        Rust crate "rama-macros"
License:        MIT OR Apache-2.0
URL:            https://github.com/plabayo/rama
#!RemoteAsset:  sha256:ea18a110bcf21e35c5f194168e6914ccea45ffdd0fea51bc4b169fbeafef6428
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro-crate-3/default) >= 3.4.0
Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.0
Requires:       crate(syn-2/full) >= 2.0.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "rama-macros"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
