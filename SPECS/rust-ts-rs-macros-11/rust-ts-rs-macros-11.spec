# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name ts-rs-macros
%global full_version 11.1.0
%global pkgname ts-rs-macros-11

Name:           rust-ts-rs-macros-11
Version:        11.1.0
Release:        %autorelease
Summary:        Rust crate "ts-rs-macros"
License:        MIT
URL:            https://github.com/Aleph-Alpha/ts-rs
#!RemoteAsset:  sha256:ee6ff59666c9cbaec3533964505d39154dc4e0a56151fdea30a09ed0301f62e2
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1/default) >= 1.0.0
Requires:       crate(quote-1/default) >= 1.0.0
Requires:       crate(syn-2/default) >= 2.0.28
Requires:       crate(syn-2/extra-traits) >= 2.0.28
Requires:       crate(syn-2/full) >= 2.0.28

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/no-serde-warnings) = %{version}

%description
Source code for takopackized Rust crate "ts-rs-macros"

%package     -n %{name}+termcolor
Summary:        Derive macro for ts-rs - feature "termcolor" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(termcolor-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-compat) = %{version}
Provides:       crate(%{pkgname}/termcolor) = %{version}

%description -n %{name}+termcolor
This metapackage enables feature "termcolor" for the Rust ts-rs-macros crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "serde-compat" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
