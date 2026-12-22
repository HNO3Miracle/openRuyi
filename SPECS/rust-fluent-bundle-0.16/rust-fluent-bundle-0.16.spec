# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name fluent-bundle
%global full_version 0.16.0
%global pkgname fluent-bundle-0.16

Name:           rust-fluent-bundle-0.16
Version:        0.16.0
Release:        %autorelease
Summary:        Rust crate "fluent-bundle"
License:        Apache-2.0 OR MIT
URL:            https://www.projectfluent.org
#!RemoteAsset:  sha256:01203cb8918f5711e73891b347816d932046f95f54207710bda99beaeb423bf4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(fluent-langneg-0.13/default) >= 0.13.0
Requires:       crate(fluent-syntax-0.12/default) >= 0.12.0
Requires:       crate(intl-memoizer-0.5/default) >= 0.5.3
Requires:       crate(intl-pluralrules-7/default) >= 7.0.0
Requires:       crate(rustc-hash-2/default) >= 2.1.0
Requires:       crate(self-cell-1/default) >= 1.2.0
Requires:       crate(smallvec-1/default) >= 1.13.0
Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/all-benchmarks) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "fluent-bundle"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
